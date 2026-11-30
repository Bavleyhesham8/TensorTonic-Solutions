## Activations become coordinates in a learned dictionary

A transformer activation is a vector at one selected token and hook. Its original coordinates can mix several patterns. An SAE learns another set of directions, the rows of the decoder matrix, and assigns each sample a nonnegative strength for each direction. A feature is one of these learned directions, not automatically a named human concept.

## Center before encoding

The decoder bias provides the shared baseline activation. Subtracting it before encoding asks the encoder to explain deviations from that baseline. The same bias is added after decoding. Omitting either occurrence changes the model, even when tensor shapes still line up.

## A sparse code is an intermediate representation

The encoder projects the centered input into feature space and adds a separate encoder bias. ReLU removes negative feature strengths. Decoding then adds the active decoder directions together. There is no output ReLU, because the reconstructed transformer activation can contain negative coordinates.

This operation alone does not guarantee sparsity. The next problem introduces a training objective that discourages large total feature activity. An overcomplete dictionary, where F exceeds D, creates more candidate directions than the original activation width.

## Keep the model identity explicit

These are the equations of this lab's basic centered ReLU SAE. A pretrained SAE may use another activation function or normalization. Later notebook cells must use that artifact's own encode and decode methods rather than assuming these equations apply unchanged.