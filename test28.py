from neurapy.apps import App
from neura_gui_data_parser.converters import parse_dict_data

from typing import Dict
import test28Dependencies
from test28Payload import test28Payloadtest2812


#Here you can add your imports, Please make sure you add them in requirements.txt and provide a compatible version with your robot

class test28(App):
    def __init__(self, robot):
        self.robot = robot
        raise NotImplementedError(f"Constructor of test28 not implemented")
        
    def init(self, payload: Dict) -> None:
        self.payload = payload
        self.local_payload: test28Payload = parse_dict_data(self.payload, test28Payload)

    def run(self) -> None:
        # Please implement the logic for executing the node here
        raise NotImplementedError(f"run of test28 not implemented")

    def finish(self):
        raise NotImplementedError(f"Finish of test28 not implemented")
