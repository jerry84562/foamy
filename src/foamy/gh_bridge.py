from System import String, Object
from System.Collections.Generic import List, Dictionary



def to_net_list(items, net_type):
    """Python list -> List[net_type]."""
    net = List[net_type]()
    for item in items:
        net.Add(item)
    return net

def to_net_data(py_dict):
    """Python dict -> Dictionary[String, Object] for CustomData."""
    data = Dictionary[String, Object]()
    for key, values in py_dict.items():
        data[key] = values
    return data