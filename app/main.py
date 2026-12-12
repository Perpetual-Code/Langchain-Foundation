from langchain_core.runnables import RunnableConfig

from app.graph import main_graph
from app.helper import get_store


def main():
    config: RunnableConfig = {"configurable": {"thread_id": "debug-run-2"}}
    namespace = ("user", "2")
    with get_store() as store:
        item = store.get(namespace=namespace, key=config)  # pyright:ignore[reportArgumentType]
        if item and item.value["business_url"] == "sunshinefoundationrepairs.com":
            print("Already saved")
        else:
            graph = main_graph()
            result = graph.invoke(
                {  # pyright:ignore[reportArgumentType]
                    "business_name": "Sunshine Foundation Repair",
                    "business_url": "sunshinefoundationrepairs.com",
                    "niche": "foundation repair",
                    "zipcode": "90011",
                    "location": "Los Angeles,CA",
                },
                config=config,
            )
            print(result)


if __name__ == "__main__":
    main()
