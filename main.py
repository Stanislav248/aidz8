from agent import Agent
from voice import record, speak


def main():
    agent = Agent()
    while input("\nEnter - говорити, q - вийти: ").strip().lower() != "q":
        try:
            command = agent.transcribe(record())
            if not command:
                print("Не почув команду")
                continue
            print(f"Команда: {command}")
            answer = agent.run(command)
            print(f"Асистент: {answer}")
            speak(answer)
        except Exception as error:
            print(f"Помилка: {error}")


if __name__ == "__main__":
    main()
