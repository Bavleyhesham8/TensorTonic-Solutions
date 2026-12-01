## Strength and frequency answer different questions

Feature strength describes one sample. Frequency describes how consistently a feature exceeds a chosen threshold across a set of samples. A feature firing once with strength 10 has low frequency, even when another feature fires weakly in every sample.

## The sample axis is the denominator

Each column is one feature and each row is one sample. Count threshold crossings down each column, then divide by the number of rows. Reducing across columns instead describes sparsity per sample, which is a useful metric but a different output.

## Thresholds define an operational measurement

The comparison is strictly greater than the threshold. A strength exactly equal to the threshold does not fire. At threshold zero this matches positive ReLU activity. A positive threshold can suppress tiny numerical activations, but changing it changes the reported frequency.

## Inactivity is evidence about a dataset

A zero count is evidence that the current batch contains no activating example. A small or unrepresentative batch cannot establish that a feature is permanently dead. In the notebook, compare training and held-out frequencies before drawing conclusions, and record the number and provenance of inspected samples.