try:
    from crewai.tools import BaseTool
    print("SUCCESS: from crewai.tools import BaseTool")
except ImportError as e:
    print(f"FAIL: from crewai.tools import BaseTool ({e})")

try:
    from crewai_tools import BaseTool
    print("SUCCESS: from crewai_tools import BaseTool")
except ImportError as e:
    print(f"FAIL: from crewai_tools import BaseTool ({e})")
