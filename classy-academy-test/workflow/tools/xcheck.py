"""Same footage as an earlier video? Compare every used window of a new edit with every clip window used in earlier videos.

The earlier videos live in `workflow/used-footage-hashes.npz`: a 64-bit difference hash (dHash, 9x8 grey) for each frame,
with the video slug and clip name. These are fingerprints only, not pictures, so no media is committed.

usage:
  python3 xcheck.py check REGISTER.csv RAW_DIR [clip ...]   # REPEAT lines = footage already used in an earlier video
  python3 xcheck.py add   REGISTER.csv RAW_DIR SLUG         # after delivery: add this video's used windows to the database
  python3 xcheck.py list                                    # videos already in the database

REGISTER.csv is the video's ASSET-REGISTER.csv (columns clip, source_in, source_out such as "0.3s").
RAW_DIR holds the clips as <clip>.mp4 (for example the work folder's raw/).
A clip is a REPEAT when at least max(2, a third) of its frames (2 fps) are within 5 bits of a frame in the database.
"""
import sys, os, csv, json, subprocess
import numpy as np

DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'used-footage-hashes.npz')


def frames(f, t0=None, t1=None, fps=1):
    a = ['ffmpeg', '-v', 'error']
    if t0 is not None: a += ['-ss', str(max(0, t0)), '-t', str(max(0.1, t1 - t0))]
    a += ['-i', f, '-vf', f'fps={fps},scale=9:8:flags=area,format=gray', '-f', 'rawvideo', '-']
    r = np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.uint8)
    r = r[:len(r) // 72 * 72].reshape(-1, 8, 9).astype(int)
    return np.packbits((r[:, :, 1:] > r[:, :, :-1]).reshape(len(r), -1), axis=1)


def load():
    if not os.path.exists(DB): return np.zeros((0, 8), np.uint8), np.zeros(0, np.int32), []
    z = np.load(DB)
    return z['H'], z['idx'], json.loads(str(z['names']))


def save(H, idx, names):
    np.savez_compressed(DB, H=H.astype(np.uint8), idx=idx.astype(np.int32), names=json.dumps(names))


def windows(register):
    w = {}
    for r in csv.DictReader(open(register)):
        k = r['clip']
        if not k: continue
        t0, t1 = float(r['source_in'].rstrip('s')), float(r['source_out'].rstrip('s'))
        a, b = w.get(k, (t0, t1)); w[k] = (min(a, t0), max(b, t1))
    return w


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    cmd = sys.argv[1]
    H, idx, names = load()
    if cmd == 'list':
        from collections import Counter
        c = Counter(names[i].split(':')[0] for i in idx)
        for slug, n in sorted(c.items()): print(f'{slug:28s} {n:6d} frames')
        return
    register, raw = sys.argv[2], sys.argv[3]
    W = windows(register)
    if cmd == 'add':
        slug = sys.argv[4]
        if any(n.startswith(slug + ':') for n in names): sys.exit(f'{slug} is already in the database')
        Hs, ids = [H], [idx]
        for k, (t0, t1) in sorted(W.items()):
            h = frames(f'{raw}/{k}.mp4', t0, t1, fps=2)
            if not len(h): print('noframes', k, file=sys.stderr); continue
            names.append(f'{slug}:{k}'); Hs.append(h); ids.append(np.full(len(h), len(names) - 1, np.int32))
        save(np.concatenate(Hs), np.concatenate(ids), names)
        print(f'added {slug}: {len(W)} clips; database now {sum(len(x) for x in ids)} frames')
        return
    if cmd != 'check': sys.exit(__doc__)
    keys = sys.argv[4:] or sorted(W)
    print(len(H), 'frames from earlier videos', file=sys.stderr)
    Hb = np.unpackbits(H, axis=1)
    for k in keys:
        t0, t1 = W.get(k, (None, None))
        q = np.unpackbits(frames(f'{raw}/{k}.mp4', t0, t1, fps=2), axis=1)
        if not len(q): print('noframes', k); continue
        d = (q[:, None, :] != Hb[None, :, :]).sum(2)
        best, j = d.min(1), d.argmin(1)
        hit = best <= 5
        if hit.sum() >= max(2, len(q) // 3):
            print(f'REPEAT {k:22s} {hit.sum()}/{len(q)} frames match  {sorted(set(names[idx[x]] for x in j[hit]))}')
        else:
            print(f'ok     {k:22s} best {best.min()}  ({hit.sum()}/{len(q)})')


if __name__ == '__main__':
    main()
