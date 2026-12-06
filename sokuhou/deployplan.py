# Test-repository stand-in: no sites, so the deploy step finds nothing to deploy.
def load_registry():
    return {"sites": []}


def relevant_files(name, files, reg, extra):
    return []
