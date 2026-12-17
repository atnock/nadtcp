import asyncio
import logging

import nadtcp


def state_changed(state):
    print(state)


async def main():
    client = nadtcp.NADReceiverTCPC338(
        '192.168.1.121', state_changed_cb=state_changed)
    await client.connect()
    try:
        await asyncio.Event().wait()  # run forever
    finally:
        await client.disconnect()


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    asyncio.run(main())
