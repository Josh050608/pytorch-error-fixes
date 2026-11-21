import torch

def segmentation_index(one_hot, ignore_index=-100):
    """Hard NCHW single-class masks -> NHW long; all-zero pixels remain ignored."""
    if not isinstance(one_hot,torch.Tensor) or one_hot.ndim!=4 or one_hot.shape[1]<1:
        raise ValueError("expected N x C x H x W")
    if type(ignore_index) is not int or 0 <= ignore_index < one_hot.shape[1]:
        raise ValueError("ignore_index must be outside class indices")
    if not bool(((one_hot==0)|(one_hot==1)).all()):
        raise ValueError("expected hard binary one-hot values")
    counts=one_hot.sum(dim=1)
    if not bool((counts<=1).all()):
        raise ValueError("multilabel pixels cannot become single class indices")
    result=one_hot.to(torch.long).argmax(dim=1)
    return result.masked_fill(counts==0,ignore_index)
