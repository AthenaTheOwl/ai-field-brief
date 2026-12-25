# LangGraph message reset on two package versions

The [upstream patch](https://github.com/langchain-ai/langgraph/pull/9735) changes the message reducer and the way a delta channel restores a null checkpoint. These two local checks use synthetic IDs and call neither a model nor a storage service.

## Run

Save the following as `reset.py`. Run the same file with each pin.

```sh
uv run --no-project --isolated --python 3.12 --with langgraph==1.2.23 python reset.py
uv run --no-project --isolated --python 3.12 --with langgraph==1.2.24 python reset.py
```

```python
from importlib.metadata import version

from langchain_core.messages import AIMessage, HumanMessage, RemoveMessage
from langgraph.channels.delta import DeltaChannel
from langgraph.graph.message import REMOVE_ALL_MESSAGES, _messages_delta_reducer

print("LangGraph", version("langgraph"))
old = HumanMessage(content="old", id="old")
early = HumanMessage(content="early", id="early")
keep = AIMessage(content="keep", id="keep")
writes = [[early], [RemoveMessage(id=REMOVE_ALL_MESSAGES), keep]]
result = _messages_delta_reducer([old], writes)
print("reset", [message.id for message in result])

try:
    channel = DeltaChannel(_messages_delta_reducer, list).from_checkpoint(None)
    channel.replay_writes([("t0", "messages", [keep])])
    print("null", [message.id for message in channel.get()])
except TypeError as exc:
    print("null", type(exc).__name__)
```

## Results

Recorded December 8 during the retrospective.

```text
LangGraph 1.2.23
reset ['old', 'early', 'keep']
null TypeError

LangGraph 1.2.24
reset ['keep']
null ['keep']
```

The first case checks the order of writes within one reducer call. The second checks the in-memory channel after one replayed write. An application using a database-backed checkpointer still needs its own round trip.
