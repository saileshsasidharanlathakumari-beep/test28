from typing import Any, Dict, List, Union
from dataclasses import dataclass

@dataclass
class Information:
   name: str
   description: str

@dataclass
class test28Payload:
   information: Information