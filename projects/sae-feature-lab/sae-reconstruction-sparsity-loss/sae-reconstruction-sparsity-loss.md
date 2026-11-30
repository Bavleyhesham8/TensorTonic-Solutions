## Reconstruction alone can use every feature

A dictionary that reconstructs the inputs accurately can still activate many features at once. Sparse autoencoders balance two objectives: preserve the input activation and make the intermediate representation selective. The coefficient controls that tradeoff and must be interpreted alongside the precise loss normalization.

## Two reductions with different meanings

Mean squared error averages squared residuals across samples and activation coordinates. The sparsity term measures total feature strength for a sample, then averages that quantity across samples. Averaging across both feature and sample axes would shrink the penalty when the dictionary grows, changing the meaning of the same coefficient.

## L1 activity differs from feature count

Two positive strengths contribute twice as much L1 activity if both strengths double. Their number of active features remains unchanged. The next problem measures activation frequency, which is a separate diagnostic. Reporting both avoids treating a smaller L1 penalty as proof that fewer features are active.

## Training needs scale control

An unconstrained decoder can grow while feature strengths shrink, lowering the penalty without improving the representation. The notebook therefore controls decoder row norms during training. This scalar-loss problem intentionally receives fixed activations and reconstructions so its numerical contract stays independent of an optimizer.