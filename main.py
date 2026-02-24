import threading
import sys
import os
import time


def get_base_path():
    if getattr(sys, "frozen", False):
        return sys._MEIPASS
    return os.path.dirname(__file__)


def start_fastmcp():
    base_path = get_base_path()
    sys.path.insert(0, base_path)

    from smartnote.backend.mcp_server import mcp
    mcp.run()


def start_streamlit():
    import streamlit.web.cli as stcli

    base_path = get_base_path()
    app_path = os.path.join(base_path, "frontend", "home.py")

    sys.argv = ["streamlit", "run", app_path]
    sys.exit(stcli.main())


if __name__ == "__main__":
    mcp_thread = threading.Thread(target=start_fastmcp, daemon=True)
    mcp_thread.start()

    time.sleep(2)

    start_streamlit()
