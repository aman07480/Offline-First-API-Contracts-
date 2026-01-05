# sync/resolver.py

def resolve_conflict(server, client):
    if client["version"] > server["version"]:
        return client  # client wins
    return server
