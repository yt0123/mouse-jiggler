import asyncio
import contextlib
import logging

import click
from rich.console import Console

from mouse_jiggler.core import MouseJiggler

console = Console()


async def run_until_cancelled(jiggler: MouseJiggler) -> None:
    """
    Run the jiggler in the background until this coroutine is cancelled (e.g. by Ctrl+C),
    then stop the jiggler and wait for it to finish cleanly.
    """
    task = asyncio.create_task(jiggler.start())
    try:
        await asyncio.Future()  # Wait forever; only cancellation gets us out.
    finally:
        jiggler.stop()
        await task


@click.command()
@click.option("-t", "--time-interval", type=click.FloatRange(min=0, min_open=True), default=60.0, show_default=True,
              help="Time interval in seconds between each jiggle.")
@click.option("-d", "--debug", is_flag=True, help="Enable debug mode to print detailed information about each jiggle.")
def jiggle(time_interval: float, debug: bool):
    """
    Jiggle the mouse cursor at regular intervals to prevent the computer
    from going to sleep or activating a screensaver.
    """
    logging.basicConfig(
        level=logging.DEBUG if debug else logging.WARNING,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    # The spinner would garble the debug log output, so only show it in normal mode.
    status = contextlib.nullcontext() if debug else console.status(
        f"[bold green]Jiggling the mouse every {time_interval:.1f} seconds... (Press Ctrl+C to stop)",
        spinner="dots",
    )

    with status, contextlib.suppress(KeyboardInterrupt):
        asyncio.run(run_until_cancelled(MouseJiggler(time_interval)))


if __name__ == "__main__":
    jiggle()
