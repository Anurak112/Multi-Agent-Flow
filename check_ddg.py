try:
    import ddgs
    print("SUCCESS: import ddgs")
except ImportError as e:
    print(f"FAIL: import ddgs ({e})")

try:
    from duckduckgo_search import DDGS
    print("SUCCESS: from duckduckgo_search import DDGS")
except ImportError as e:
    print(f"FAIL: from duckduckgo_search import DDGS ({e})")
