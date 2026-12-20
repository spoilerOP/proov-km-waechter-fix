# Technical review — AI-assisted draft for participant review

## What the agent got wrong
This draft records the agent's actual checks rather than claiming a personal observation by the participant. No participant correction has yet been recorded. The original code's quiet mistake was multiplying kilometres by 1.609 rather than 0.621371; 100 km printed as 160.9 miles, rather than about 62.1. The agent found this during its helper review.

## What was checked before accepting the work
The original pytest suite had three failures. After the changes, all six tests passed, including a new test with a missing last-service reading. The acceptance script confirms that 14,900 km generates approximately 99.3% wear, that the fixed report average is 59.67%, and that the 15,000 km interval and 80% threshold are untouched in both code and settings.cfg. The original verifier, data and settings were not modified. Unknown service readings are excluded from the average rather than interpreted as zero.

## What the data actually said
Among 120 cars, the 26 that broke down had travelled an average of 11,678 km since service, compared with 7,261 km for those that did not. Daily kilometres (160 vs 131) and load factor (0.60 vs 0.51) also differed, while both groups had almost identical average odometers and ages. The risk score uses the three separating factors, weighted by standardized gaps. It is a relative index and not a calibrated probability of breakdown.
