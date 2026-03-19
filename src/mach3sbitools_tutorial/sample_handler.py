from .parameter_handler import ParameterHandler

class SampleHandler:
    def __init__(self, parameter_handler: ParameterHandler):
        self.parameter_handler = parameter_handler

    def reweight(self):
        ...

    def get_parameter_bins(self):
        ...