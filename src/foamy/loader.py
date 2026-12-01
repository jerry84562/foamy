"""Load Rhino, Grasshopper and ABxM so their namespaces can be imported.

Set the ABXM_DIR or RHINO_DIR environment variable to override the default paths.
"""

import os

RHINO_DIR = os.environ.get("RHINO_DIR", r"C:\Program Files\Rhino 8")
ABXM_DIR = os.environ.get(
    "ABXM_DIR", r"D:\ITECH\ABxM.Core-1.7.0\ABxM.Core-1.7.0\AbmFramework.Core"
)


def _load():
    try:
        import Rhino  # noqa: F401  (already available inside Rhino/Grasshopper)
    except ImportError:
        import rhinoinside

        rhinoinside.load(os.path.join(RHINO_DIR, "System"))

    import clr
    from System import AppDomain

    grasshopper_dir = os.path.join(RHINO_DIR, "Plug-ins", "Grasshopper")

    # Dependencies first. Skip assemblies that are already loaded, so that
    # Grasshopper's installed copy of ABxM is reused rather than duplicated.
    for folder, name in (
        (grasshopper_dir, "GH_IO"),
        (grasshopper_dir, "Grasshopper"),
        (ABXM_DIR, "ABxM.Core"),
    ):
        loaded = {a.GetName().Name for a in AppDomain.CurrentDomain.GetAssemblies()}
        if name in loaded:
            clr.AddReference(name)
        else:
            clr.AddReference(os.path.join(folder, name + ".dll"))


_load()
