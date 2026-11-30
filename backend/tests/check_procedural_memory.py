from src.memory.procedural import (
    PROCEDURES,
    get_agent_procedures,
    build_agent_prompt
)


def main():

    agents = [
        "reservation",
        "concierge",
        "guest_services"
    ]

    procedure_ids = [
        procedure.procedure_id
        for procedure in PROCEDURES
    ]

    assert len(procedure_ids) == len(set(procedure_ids))

    for agent in agents:

        procedures = get_agent_procedures(agent)

        assert procedures

        assert all(
            procedure.agent == agent
            for procedure in procedures
        )

        prompt = build_agent_prompt(
            agent=agent,
            base_prompt="Current date: {current_date}"
        )

        rendered_prompt = prompt.format(
            current_date="2026-11-30"
        )

        assert "STANDARD OPERATING PROCEDURES" in prompt

        assert "2026-11-30" in rendered_prompt

        for procedure in procedures:

            assert procedure.procedure_id in prompt

            assert procedure.version in prompt

        print(f"\nAgent: {agent}")

        for procedure in procedures:

            print(
                f"  {procedure.procedure_id} "
                f"v{procedure.version}"
            )

    print("\nPASS: Procedural memory checks completed.")


if __name__ == "__main__":
    main()