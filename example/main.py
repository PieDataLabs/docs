import argparse

from piedemo.async_page import AsyncPage
from piedemo.fastweb import Web
from piedemo.fields.containers.comment_box import CommentBoxCard
from piedemo.fields.containers.sequence import SequenceCard
from piedemo.fields.outputs.colored_text import ptext


class MainPage(AsyncPage):
    def __init__(
        self,
    ):
        super(MainPage, self).__init__()
        self.fields = CommentBoxCard(
            SequenceCard(
                [ptext("Hello")],
                sx={
                    "height": "100%",
                    "minHeight": "100vh",
                    "justifyContent": "center",
                    "display": "flex",
                    "flexDirection": "column",
                    "alignItems": "center",
                    "width": "100%",
                    "minWidth": "100vw",
                },
            )
        )


class Main2Page(AsyncPage):
    def __init__(
        self,
    ):
        super(Main2Page, self).__init__()
        self.fields = CommentBoxCard(
            SequenceCard(
                [ptext("Hello")],
                sx={
                    "height": "100%",
                    "minHeight": "100vh",
                    "justifyContent": "center",
                    "display": "flex",
                    "flexDirection": "column",
                    "alignItems": "center",
                    "width": "100%",
                    "minWidth": "100vw",
                },
            ),
            name="1000",
        )


def parse_args():
    backend_parser = argparse.ArgumentParser()
    backend_parser.add_argument("--host", default="0.0.0.0", type=str)
    backend_parser.add_argument("--port", default=8008, type=int)
    backend_parser.add_argument("--debug", action="store_true")
    args = backend_parser.parse_args()
    return args


def start_backend(host: str, port: int, debug: bool):
    web = Web(
        {"1": MainPage(), "2": Main2Page()},
        use_socketio_support=True,
        enable_cors=True,
        disable_serving=True,
        serving_url="http://localhost:5173",
        cors_origins=["http://localhost:8008", "http://localhost:5173"],
    )
    web.run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    start_backend(**vars(parse_args()))
