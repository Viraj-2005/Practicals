from xmlrpc.server import SimpleXMLRPCServer


class ReusableXMLRPCServer(SimpleXMLRPCServer):
    allow_reuse_address = True


def minimum(a, b):
    """Remote procedure: return the smaller of two integers."""
    return a if a < b else b


if __name__ == "__main__":
    server = ReusableXMLRPCServer(("localhost", 8000), allow_none=True)
    print("RPC Server ready")
    server.register_function(minimum, "minimum")
    server.serve_forever()
