# Stub: the RaSP inference path (ds_pred) never plots; helpers.py imports these names at module
# top, so we provide no-ops to avoid a matplotlib dependency in the inference image.
def learning_curve_cavity(*args, **kwargs):
    pass

def learning_curve_ds(*args, **kwargs):
    pass

def hist_plot(*args, **kwargs):
    pass
