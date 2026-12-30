"""Replace the audio descriptor of a CREMA-D .npz with wav2vec 2.0. Resumable."""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from femo import features  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help=".npz that already holds video")
    ap.add_argument("--audios", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()

    base = dict(np.load(args.base))
    ids = [str(i) for i in base["ids"]]
    parts = args.out.with_suffix("")
    parts.mkdir(parents=True, exist_ok=True)
    encode = features.Wav2Vec()
    for start in range(0, len(ids), 200):
        part = parts / f"{start:06d}.npy"
        if not part.exists():
            np.save(part, np.stack([encode(features.load_audio(args.audios / f"{i}.wav"))
                                    for i in ids[start:start + 200]]))
            print(f"{min(start + 200, len(ids))} / {len(ids)}", flush=True)
    base["audio"] = np.concatenate([np.load(p) for p in sorted(parts.glob("*.npy"))])
    assert len(base["audio"]) == len(ids)
    np.savez_compressed(args.out, **base)
    print("done")


if __name__ == "__main__":
    main()
