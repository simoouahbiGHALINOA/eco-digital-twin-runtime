"""Run a deterministic five-step twin simulation."""

from . import TwinState, advance


def main() -> None:
    state = TwinState(position_m=0, velocity_m_s=0, temperature_c=25)
    for _ in range(5):
        state = advance(
            state,
            acceleration_m_s2=0.5,
            ambient_temperature_c=30,
            seconds=1,
        )
    print(state)


if __name__ == "__main__":
    main()
