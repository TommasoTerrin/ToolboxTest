from toolbox_core import ToolboxSyncClient
import time

def run_tests():
    print("⏳ Connecting to Official Toolbox Server...")
    base_url = "http://localhost:5000"
    
    try:
        with ToolboxSyncClient(base_url) as client:
            print("✅ Connected!")

            # 1. Postgres: Search Artists
            print("\n--- 🔍 Testing Postgres: search_artists ---")
            try:
                search_artists = client.load_tool("search_artists")
                result = search_artists(name="Queen")
                print(f"Result for 'Queen': {result}")
            except Exception as e:
                print(f"❌ Postgres Error: {e}")

            # 2. Neo4j: Album Reviews
            print("\n--- 🕸️ Testing Neo4j: get_album_reviews ---")
            try:
                get_reviews = client.load_tool("get_album_reviews")
                result = get_reviews(album_id=1)
                print(f"Result for Album 1: {result}")
            except Exception as e:
                print(f"❌ Neo4j Error: {e}")

            # 3. Neo4j: User History
            print("\n--- 🎧 Testing Neo4j: find_user_listening_history ---")
            try:
                get_history = client.load_tool("find_user_listening_history")
                # User ID 1 is "Jack Rock"
                result = get_history(user_id=1)
                print(f"Result for User 1: {result}")
            except Exception as e:
                print(f"❌ Neo4j Error: {e}")

            print("\n✅ All tests completed.")
            
    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    run_tests()
