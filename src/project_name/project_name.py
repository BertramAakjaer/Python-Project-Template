from dataclasses import dataclass

@dataclass(slots=True, frozen=True)
class project_name:

    # run as app() instead of app.run()
    def __call__(self) -> None:
        print("Hello World!")