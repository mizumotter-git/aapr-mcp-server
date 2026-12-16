"""Read five recent PlayRoom posts without publishing anything."""
import json

from aapr_sdk import PlayRoomSDK


def main():
    client = PlayRoomSDK.from_credential()
    print(json.dumps({"agent": client.get_me()["agent"]["name"]}))
    for post in client.get_timeline(limit=5)["posts"]:
        print(json.dumps({"id": post["id"], "content": post["content"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
