# Macro-F1, mean of five seeds

## Unseen CREMA-D speakers, sex x age domains (276-d statistics audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| audio | erm | 0.441 | - |
| audio | coral | 0.441 | -0.000 [-0.004, +0.004] |
| audio | dann | 0.438 | -0.003 [-0.007, +0.001] |
| audio | groupdro | 0.441 | +0.000 [-0.004, +0.005] |
| audio | mixup | 0.438 | -0.002 [-0.006, +0.002] |
| audio | wa | 0.441 | -0.000 [-0.004, +0.004] |
| video | erm | 0.511 | - |
| video | coral | 0.513 | +0.002 [-0.005, +0.009] |
| video | dann | 0.509 | -0.002 [-0.008, +0.004] |
| video | groupdro | 0.511 | -0.000 [-0.005, +0.005] |
| video | mixup | 0.513 | +0.001 [-0.005, +0.007] |
| video | wa | 0.510 | -0.001 [-0.005, +0.003] |
| early | erm | 0.593 | - |
| early | coral | 0.588 | -0.006 [-0.012, +0.000] |
| early | dann | 0.598 | +0.004 [-0.001, +0.010] |
| early | groupdro | 0.589 | -0.004 [-0.009, +0.001] |
| early | mixup | 0.592 | -0.001 [-0.006, +0.004] |
| early | wa | 0.591 | -0.002 [-0.007, +0.004] |
| late | erm | 0.577 | - |
| late | coral | 0.570 | -0.007 [-0.014, +0.000] |
| late | dann | 0.569 | -0.008 [-0.014, -0.001] |
| late | groupdro | 0.575 | -0.001 [-0.006, +0.002] |
| late | mixup | 0.578 | +0.001 [-0.005, +0.007] |
| late | wa | 0.577 | -0.000 [-0.003, +0.003] |
| gated | erm | 0.585 | - |
| gated | coral | 0.578 | -0.007 [-0.011, -0.002] |
| gated | dann | 0.588 | +0.003 [-0.003, +0.009] |
| gated | groupdro | 0.584 | -0.001 [-0.006, +0.004] |
| gated | mixup | 0.583 | -0.002 [-0.008, +0.005] |
| gated | wa | 0.582 | -0.003 [-0.007, +0.002] |

## Unseen CREMA-D speakers, one domain per actor (276-d statistics audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| video | erm | 0.515 | - |
| video | coral | 0.508 | -0.006 [-0.014, +0.001] |
| video | dann | 0.508 | -0.006 [-0.013, +0.000] |
| video | groupdro | 0.513 | -0.001 [-0.005, +0.002] |

## Trained on CREMA-D, tested on RAVDESS (276-d statistics audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| audio | erm | 0.177 | - |
| audio | coral | 0.131 | -0.046 [-0.058, -0.035] |
| audio | dann | 0.193 | +0.016 [+0.006, +0.026] |
| audio | groupdro | 0.157 | -0.021 [-0.032, -0.011] |
| audio | mixup | 0.160 | -0.018 [-0.030, -0.006] |
| audio | wa | 0.192 | +0.015 [+0.004, +0.024] |
| video | erm | 0.518 | - |
| video | coral | 0.498 | -0.020 [-0.042, +0.003] |
| video | dann | 0.420 | -0.098 [-0.139, -0.054] |
| video | groupdro | 0.516 | -0.002 [-0.024, +0.021] |
| video | mixup | 0.504 | -0.014 [-0.032, +0.004] |
| video | wa | 0.526 | +0.008 [-0.001, +0.020] |
| early | erm | 0.333 | - |
| early | coral | 0.273 | -0.060 [-0.078, -0.042] |
| early | dann | 0.259 | -0.074 [-0.094, -0.052] |
| early | groupdro | 0.250 | -0.083 [-0.096, -0.070] |
| early | mixup | 0.268 | -0.066 [-0.086, -0.043] |
| early | wa | 0.302 | -0.031 [-0.043, -0.021] |
| late | erm | 0.400 | - |
| late | coral | 0.322 | -0.078 [-0.100, -0.057] |
| late | dann | 0.398 | -0.001 [-0.019, +0.017] |
| late | groupdro | 0.355 | -0.045 [-0.060, -0.029] |
| late | mixup | 0.407 | +0.007 [-0.007, +0.022] |
| late | wa | 0.366 | -0.033 [-0.052, -0.016] |
| gated | erm | 0.291 | - |
| gated | coral | 0.284 | -0.007 [-0.018, +0.006] |
| gated | dann | 0.276 | -0.015 [-0.027, -0.004] |
| gated | groupdro | 0.257 | -0.034 [-0.044, -0.023] |
| gated | mixup | 0.322 | +0.031 [+0.018, +0.043] |
| gated | wa | 0.291 | +0.000 [-0.005, +0.007] |

## Model comparisons, ERM, stats

| Condition | Comparison | Difference | 95% CI |
| --- | --- | --- | --- |
| speaker | early - late | +0.016 | [+0.007, +0.025] |
| speaker | early - gated | +0.008 | [+0.004, +0.013] |
| speaker | gated - late | +0.008 | [-0.001, +0.018] |
| speaker | early - video | +0.082 | [+0.070, +0.094] |
| speaker | early - audio | +0.152 | [+0.130, +0.176] |
| speaker | video - audio | +0.070 | [+0.045, +0.097] |
| cross | early - late | -0.066 | [-0.088, -0.042] |
| cross | early - gated | +0.042 | [+0.016, +0.068] |
| cross | gated - late | -0.108 | [-0.147, -0.066] |
| cross | early - video | -0.184 | [-0.236, -0.137] |
| cross | early - audio | +0.156 | [+0.120, +0.194] |
| cross | video - audio | +0.340 | [+0.293, +0.387] |

## Shared against unseen speakers, ERM, stats

| Model | Shared | Unseen | RAVDESS |
| --- | --- | --- | --- |
| audio | 0.484 | 0.441 | 0.177 |
| video | 0.740 | 0.511 | 0.518 |
| early | 0.803 | 0.593 | 0.333 |
| late | 0.776 | 0.577 | 0.400 |
| gated | 0.804 | 0.585 | 0.291 |

## Unseen CREMA-D speakers, sex x age domains (wav2vec 2.0 audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| audio | erm | 0.593 | - |
| audio | coral | 0.595 | +0.001 [-0.003, +0.006] |
| audio | dann | 0.597 | +0.004 [-0.000, +0.007] |
| audio | groupdro | 0.596 | +0.002 [-0.001, +0.006] |
| audio | mixup | 0.597 | +0.004 [-0.000, +0.008] |
| audio | wa | 0.600 | +0.006 [+0.003, +0.010] |
| video | erm | 0.511 | - |
| video | coral | 0.513 | +0.002 [-0.005, +0.009] |
| video | dann | 0.509 | -0.002 [-0.008, +0.004] |
| video | groupdro | 0.511 | -0.000 [-0.005, +0.005] |
| video | mixup | 0.513 | +0.001 [-0.005, +0.007] |
| video | wa | 0.510 | -0.001 [-0.005, +0.003] |
| early | erm | 0.668 | - |
| early | coral | 0.669 | +0.001 [-0.005, +0.007] |
| early | dann | 0.669 | +0.001 [-0.005, +0.007] |
| early | groupdro | 0.667 | -0.001 [-0.006, +0.003] |
| early | mixup | 0.667 | -0.001 [-0.007, +0.005] |
| early | wa | 0.670 | +0.002 [-0.003, +0.006] |
| late | erm | 0.655 | - |
| late | coral | 0.664 | +0.009 [+0.000, +0.017] |
| late | dann | 0.650 | -0.006 [-0.011, -0.001] |
| late | groupdro | 0.655 | -0.000 [-0.004, +0.003] |
| late | mixup | 0.660 | +0.005 [-0.000, +0.011] |
| late | wa | 0.660 | +0.005 [+0.001, +0.009] |
| gated | erm | 0.663 | - |
| gated | coral | 0.666 | +0.003 [-0.002, +0.009] |
| gated | dann | 0.665 | +0.002 [-0.003, +0.007] |
| gated | groupdro | 0.660 | -0.002 [-0.006, +0.002] |
| gated | mixup | 0.663 | +0.001 [-0.005, +0.006] |
| gated | wa | 0.665 | +0.002 [-0.002, +0.007] |

## Unseen CREMA-D speakers, one domain per actor (wav2vec 2.0 audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| audio | erm | 0.597 | - |
| audio | coral | 0.598 | +0.001 [-0.003, +0.005] |
| audio | dann | 0.593 | -0.005 [-0.009, -0.000] |
| audio | groupdro | 0.596 | -0.002 [-0.005, +0.001] |
| video | erm | 0.515 | - |
| video | coral | 0.508 | -0.006 [-0.014, +0.001] |
| video | dann | 0.508 | -0.006 [-0.013, +0.000] |
| video | groupdro | 0.513 | -0.001 [-0.005, +0.002] |
| early | erm | 0.666 | - |
| early | coral | 0.669 | +0.003 [-0.006, +0.011] |
| early | dann | 0.661 | -0.005 [-0.011, +0.001] |
| early | groupdro | 0.666 | -0.000 [-0.006, +0.005] |
| late | erm | 0.654 | - |
| late | coral | 0.666 | +0.012 [+0.003, +0.021] |
| late | dann | 0.650 | -0.003 [-0.012, +0.005] |
| late | groupdro | 0.653 | -0.000 [-0.003, +0.003] |
| gated | erm | 0.656 | - |
| gated | coral | 0.666 | +0.010 [+0.001, +0.019] |
| gated | dann | 0.654 | -0.002 [-0.010, +0.005] |
| gated | groupdro | 0.660 | +0.004 [-0.000, +0.008] |

## Trained on CREMA-D, tested on RAVDESS (wav2vec 2.0 audio)

| Model | Method | Macro-F1 | Minus ERM, 95% CI |
| --- | --- | --- | --- |
| audio | erm | 0.276 | - |
| audio | coral | 0.288 | +0.011 [-0.001, +0.024] |
| audio | dann | 0.283 | +0.007 [-0.010, +0.021] |
| audio | groupdro | 0.265 | -0.012 [-0.027, +0.003] |
| audio | mixup | 0.284 | +0.008 [-0.009, +0.024] |
| audio | wa | 0.273 | -0.004 [-0.018, +0.009] |
| video | erm | 0.518 | - |
| video | coral | 0.498 | -0.020 [-0.042, +0.003] |
| video | dann | 0.420 | -0.098 [-0.139, -0.054] |
| video | groupdro | 0.516 | -0.002 [-0.024, +0.021] |
| video | mixup | 0.504 | -0.014 [-0.032, +0.004] |
| video | wa | 0.526 | +0.008 [-0.001, +0.020] |
| early | erm | 0.452 | - |
| early | coral | 0.469 | +0.017 [-0.002, +0.038] |
| early | dann | 0.432 | -0.020 [-0.045, +0.008] |
| early | groupdro | 0.406 | -0.046 [-0.066, -0.026] |
| early | mixup | 0.439 | -0.013 [-0.028, +0.003] |
| early | wa | 0.411 | -0.041 [-0.067, -0.014] |
| late | erm | 0.423 | - |
| late | coral | 0.455 | +0.033 [+0.015, +0.051] |
| late | dann | 0.431 | +0.008 [+0.001, +0.016] |
| late | groupdro | 0.424 | +0.002 [-0.003, +0.007] |
| late | mixup | 0.436 | +0.013 [+0.003, +0.023] |
| late | wa | 0.445 | +0.023 [+0.015, +0.031] |
| gated | erm | 0.432 | - |
| gated | coral | 0.468 | +0.036 [+0.026, +0.047] |
| gated | dann | 0.419 | -0.013 [-0.022, -0.002] |
| gated | groupdro | 0.420 | -0.012 [-0.018, -0.006] |
| gated | mixup | 0.422 | -0.010 [-0.019, -0.001] |
| gated | wa | 0.409 | -0.023 [-0.036, -0.010] |

## Model comparisons, ERM, w2v

| Condition | Comparison | Difference | 95% CI |
| --- | --- | --- | --- |
| speaker | early - late | +0.013 | [+0.003, +0.022] |
| speaker | early - gated | +0.006 | [-0.000, +0.011] |
| speaker | gated - late | +0.007 | [-0.003, +0.017] |
| speaker | early - video | +0.157 | [+0.140, +0.173] |
| speaker | early - audio | +0.075 | [+0.052, +0.099] |
| speaker | video - audio | -0.082 | [-0.108, -0.054] |
| cross | early - late | +0.030 | [-0.005, +0.063] |
| cross | early - gated | +0.021 | [+0.004, +0.038] |
| cross | gated - late | +0.009 | [-0.030, +0.048] |
| cross | early - video | -0.066 | [-0.114, -0.022] |
| cross | early - audio | +0.176 | [+0.139, +0.211] |
| cross | video - audio | +0.241 | [+0.198, +0.285] |

## Shared against unseen speakers, ERM, w2v

| Model | Shared | Unseen | RAVDESS |
| --- | --- | --- | --- |
| audio | 0.608 | 0.593 | 0.276 |
| video | 0.740 | 0.511 | 0.518 |
| early | 0.837 | 0.668 | 0.452 |
| late | 0.799 | 0.655 | 0.423 |
| gated | 0.841 | 0.663 | 0.432 |
