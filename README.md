# emotion-generalize

Audio-visual emotion recognition tested on speakers, and on a corpus, that the
model never saw in training.

No audio, video or labels from the test domain are used for training, scaling or
model selection. Full tables are in [`results/summary.md`](results/summary.md).

| ERM, macro-F1 | Speakers shared | Speakers unseen | RAVDESS |
| --- | --- | --- | --- |
| video | 0.740 | 0.511 | 0.518 |
| audio (wav2vec 2.0) | 0.608 | 0.593 | 0.276 |
| early fusion | 0.837 | 0.668 | 0.452 |
| late fusion | 0.799 | 0.655 | 0.423 |
| gated fusion | 0.841 | 0.663 | 0.432 |

## Setting

| Part | Choice |
| --- | --- |
| Data | CREMA-D (7,442 clips, 91 actors); RAVDESS speech, six shared emotions (1,056 clips, 24 actors) |
| Audio | 276-d time-averaged statistics, or wav2vec 2.0 (base) mean and std |
| Video | 16 frames, one face box per clip, ImageNet ResNet-18, mean and std |
| Fusion | early, late, gated |
| Methods | ERM, class-conditional CORAL, DANN, GroupDRO, mixup, weight averaging |
| Domains | sex x age groups, or one domain per training actor |
| Splits | 5 speaker-disjoint folds: 3 train, 1 validate, 1 test |
| Scores | macro-F1 and UAR over 5 seeds; paired bootstrap over speakers |

Each method gets six settings per fold, chosen on validation speakers with one
seed. `wa` averages epoch weights from the sixth epoch on; it is simpler than
SWAD. The CORAL term is averaged over dimensions.

## Run

    pip install -r requirements.txt
    python -m pytest                      # synthetic data only
    python scripts/download_crema.py --out data/crema
    python scripts/download_ravdess.py --out data/ravdess
    python scripts/extract_features.py --corpus crema --root data/crema --audio-only --out features/crema_audio.npz
    python scripts/add_video.py --audio features/crema_audio.npz --videos data/crema/VideoFlash --out features/crema.npz
    python scripts/add_wav2vec.py --base features/crema.npz --audios data/crema/AudioWAV --out features/crema_w2v.npz
    python scripts/extract_features.py --corpus ravdess --root data/ravdess --out features/ravdess.npz
    python scripts/add_wav2vec.py --base features/ravdess.npz --audios data/ravdess --out features/ravdess_w2v.npz
    scripts/run_all.sh {stats,w2v}_{speaker,cross}:{audio,video,early,late,gated}
    scripts/run_all.sh {stats,w2v}_random:{audio,video,early,late,gated}
    scripts/run_all.sh {stats,w2v}_actor:{audio,video,early,late,gated}
    python scripts/summarise.py

Video does not depend on the audio descriptor, so the video results under
`w2v_*` are copies of those under `stats_*`. The per-actor runs on the 276-d
audio statistics were not done.

Datasets and features are not committed. CREMA-D is under ODbL and RAVDESS under
CC BY-NC-SA 4.0.
