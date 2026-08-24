import streamlit as st
import random
import time
import math
import io
import wave
import base64

st.set_page_config(
    page_title="Mini Game Studio",
    page_icon="🎮",
    layout="wide"
)

# -----------------------------
# SOUND
# -----------------------------

def make_sound(frequency, duration):
    sample_rate = 44100
    audio = io.BytesIO()

    with wave.open(audio, "wb") as sound:
        sound.setnchannels(1)
        sound.setsampwidth(2)
        sound.setframerate(sample_rate)

        for i in range(int(sample_rate * duration)):
            value = int(
                32767
                * 0.25
                * math.sin(
                    2 * math.pi * frequency * i / sample_rate
                )
            )

            sound.writeframes(
                value.to_bytes(
                    2,
                    byteorder="little",
                    signed=True
                )
            )

    audio.seek(0)
    return audio


def play_sound(frequency, duration):
    if st.session_state.sound:
        audio = make_sound(frequency, duration)
        audio_data = audio.read()
        encoded = base64.b64encode(audio_data).decode()

        st.markdown(
            f"""
            <audio autoplay>
                <source src="data:audio/wav;base64,{encoded}" type="audio/wav">
            </audio>
            """,
            unsafe_allow_html=True
        )


# -----------------------------
# SESSION STATE
# -----------------------------

if "wins" not in st.session_state:
    st.session_state.wins = 0

if "games_played" not in st.session_state:
    st.session_state.games_played = 0

if "sound" not in st.session_state:
    st.session_state.sound = True

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

if "rps_round" not in st.session_state:
    st.session_state.rps_round = False

if "tic_board" not in st.session_state:
    st.session_state.tic_board = [""] * 9

if "tic_turn" not in st.session_state:
    st.session_state.tic_turn = "X"

if "dice_result" not in st.session_state:
    st.session_state.dice_result = None

if "click_score" not in st.session_state:
    st.session_state.click_score = 0

if "target_number" not in st.session_state:
    st.session_state.target_number = random.randint(1, 10)

if "reaction_start" not in st.session_state:
    st.session_state.reaction_start = None

if "reaction_ready" not in st.session_state:
    st.session_state.reaction_ready = False

if "word" not in st.session_state:
    st.session_state.word = random.choice([
        "python",
        "computer",
        "gaming",
        "streamlit",
        "programming",
        "keyboard",
        "internet"
    ])


# -----------------------------
# GAME LIST
# -----------------------------

games = {
    "🧠 Brain Games": [
        "🔢 Number Guessing",
        "🧠 Trivia Quiz",
        "🔤 Word Scramble",
        "🧩 Riddle Challenge",
        "➕ Math Challenge",
        "🧠 Memory Game"
    ],

    "⚔️ Classic Games": [
        "✊ Rock Paper Scissors",
        "🪙 Coin Flip",
        "🎲 Dice Roller",
        "🔴 Higher or Lower"
    ],

    "🏆 Challenges": [
        "🎯 Click Challenge",
        "⚡ Reaction Test",
        "🏹 Target Challenge",
        "⏱️ Time Guess",
        "🔢 Number Merge"
    ],

    "🎮 Arcade Games": [
        "🟦 Tic-Tac-Toe",
        "🟡 Connect Four",
        "🐍 Snake",
        "🏓 Pong",
        "🚀 Space Dodger"
    ]
}


# -----------------------------
# BACKGROUNDS
# -----------------------------

backgrounds = {
    "🏠 Home": "#10131f",

    "🔢 Number Guessing": "#172554",
    "🧠 Trivia Quiz": "#3b1764",
    "🔤 Word Scramble": "#064e3b",
    "🧩 Riddle Challenge": "#78350f",
    "➕ Math Challenge": "#164e63",
    "🧠 Memory Game": "#581c87",

    "✊ Rock Paper Scissors": "#7f1d1d",
    "🪙 Coin Flip": "#713f12",
    "🎲 Dice Roller": "#1e3a8a",
    "🔴 Higher or Lower": "#831843",

    "🎯 Click Challenge": "#14532d",
    "⚡ Reaction Test": "#9a3412",
    "🏹 Target Challenge": "#1e40af",
    "⏱️ Time Guess": "#4c1d95",
    "🔢 Number Merge": "#7c2d12",

    "🟦 Tic-Tac-Toe": "#164e63",
    "🟡 Connect Four": "#854d0e",
    "🐍 Snake": "#166534",
    "🏓 Pong": "#1e3a8a",
    "🚀 Space Dodger": "#111827"
}


# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("🎮 Mini Game Studio")

category = st.sidebar.radio(
    "Choose a Category",
    list(games.keys())
)

game = st.sidebar.selectbox(
    "Choose a Game",
    games[category]
)

st.sidebar.divider()

st.sidebar.subheader("⚙️ Settings")

st.session_state.sound = st.sidebar.toggle(
    "🔊 Sound Effects",
    value=st.session_state.sound
)

if st.sidebar.button("🔄 Reset Stats"):
    st.session_state.wins = 0
    st.session_state.games_played = 0
    st.rerun()

st.sidebar.divider()

st.sidebar.metric(
    "🏆 Wins",
    st.session_state.wins
)

st.sidebar.metric(
    "🎮 Games Played",
    st.session_state.games_played
)


# -----------------------------
# BACKGROUND
# -----------------------------

background = backgrounds.get(game, "#10131f")

st.markdown(
    f"""
    <style>

    .stApp {{
        background: {background};
        transition: background 0.5s ease;
    }}

    [data-testid="stSidebar"] {{
        background: rgba(5, 10, 20, 0.95);
    }}

    .block-container {{
        max-width: 1200px;
        padding-top: 2rem;
    }}

    .stButton > button {{
        border-radius: 12px;
        font-weight: bold;
        min-height: 45px;
    }}

    .stButton > button:hover {{
        transform: scale(1.03);
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# HOME
# -----------------------------

if game == "🏠 Home":

    st.title("🎮 Mini Game Studio")

    st.subheader("Welcome to the Mini Game Studio!")

    st.write(
        "Choose a category and game from the left side."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🎮 Games",
            "20"
        )

    with col2:
        st.metric(
            "🏆 Wins",
            st.session_state.wins
        )

    with col3:
        st.metric(
            "📊 Games Played",
            st.session_state.games_played
        )

    st.divider()

    st.header("📂 Game Categories")

    for category_name, category_games in games.items():

        with st.expander(category_name):

            for item in category_games:
                st.write("• " + item)

    st.info(
        "💡 Select a game from the sidebar to start playing!"
    )


# -----------------------------
# NUMBER GUESSING
# -----------------------------

elif game == "🔢 Number Guessing":

    st.title("🔢 Number Guessing")

    st.write(
        "Guess the number between 1 and 100!"
    )

    guess = st.number_input(
        "Your Guess",
        min_value=1,
        max_value=100,
        step=1
    )

    if st.button("🎯 Guess"):

        st.session_state.games_played += 1

        if guess == st.session_state.number:

            st.success("🎉 You guessed it!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

            st.session_state.number = random.randint(1, 100)

        elif guess < st.session_state.number:

            st.warning("📈 Too low!")

            play_sound(250, 0.2)

        else:

            st.warning("📉 Too high!")

            play_sound(250, 0.2)

    if st.button("🔄 New Number"):

        st.session_state.number = random.randint(1, 100)

        st.rerun()


# -----------------------------
# TRIVIA QUIZ
# -----------------------------

elif game == "🧠 Trivia Quiz":

    st.title("🧠 Trivia Quiz")

    questions = [
        (
            "What is the capital of Nigeria?",
            ["Lagos", "Abuja", "Kano", "Ibadan"],
            "Abuja"
        ),
        (
            "Which planet is known as the Red Planet?",
            ["Earth", "Mars", "Venus", "Jupiter"],
            "Mars"
        ),
        (
            "How many days are in a week?",
            ["5", "6", "7", "8"],
            "7"
        ),
        (
            "What language are we using to build this app?",
            ["Java", "Python", "C++", "HTML"],
            "Python"
        ),
        (
            "What does CPU stand for?",
            [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Computer Processing User"
            ],
            "Central Processing Unit"
        )
    ]

    question, options, answer = random.choice(questions)

    st.subheader(question)

    choice = st.radio(
        "Choose an answer",
        options
    )

    if st.button("✅ Submit Answer"):

        st.session_state.games_played += 1

        if choice == answer:

            st.success("🎉 Correct!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ Wrong!")

            st.info("Answer: " + answer)

            play_sound(250, 0.2)


# -----------------------------
# WORD SCRAMBLE
# -----------------------------

elif game == "🔤 Word Scramble":

    st.title("🔤 Word Scramble")

    scrambled = "".join(
        random.sample(
            st.session_state.word,
            len(st.session_state.word)
        )
    )

    st.subheader("Unscramble this word:")

    st.code(scrambled)

    answer = st.text_input("Your Answer")

    if st.button("✅ Check"):

        st.session_state.games_played += 1

        if answer.lower() == st.session_state.word:

            st.success("🎉 Correct!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

            st.session_state.word = random.choice([
                "python",
                "computer",
                "gaming",
                "streamlit",
                "programming",
                "keyboard"
            ])

        else:

            st.error("❌ Try again!")

            play_sound(250, 0.2)


# -----------------------------
# RIDDLE
# -----------------------------

elif game == "🧩 Riddle Challenge":

    st.title("🧩 Riddle Challenge")

    riddles = [
        (
            "What has keys but cannot open locks?",
            "keyboard"
        ),
        (
            "What has hands but cannot clap?",
            "clock"
        ),
        (
            "What gets wetter as it dries?",
            "towel"
        ),
        (
            "What has a face and two hands but no arms?",
            "clock"
        )
    ]

    riddle, answer = random.choice(riddles)

    st.subheader(riddle)

    user_answer = st.text_input("Your Answer")

    if st.button("🔍 Check"):

        st.session_state.games_played += 1

        if user_answer.lower().strip() == answer:

            st.success("🎉 Correct!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ Not quite!")

            st.info("Answer: " + answer)


# -----------------------------
# MATH CHALLENGE
# -----------------------------

elif game == "➕ Math Challenge":

    st.title("➕ Math Challenge")

    a = random.randint(1, 20)
    b = random.randint(1, 20)

    operation = random.choice(["+", "-", "*"])

    if operation == "+":
        answer = a + b

    elif operation == "-":
        answer = a - b

    else:
        answer = a * b

    st.subheader(
        f"What is {a} {operation} {b}?"
    )

    user_answer = st.number_input(
        "Answer",
        step=1
    )

    if st.button("✅ Submit"):

        st.session_state.games_played += 1

        if user_answer == answer:

            st.success("🎉 Correct!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ Wrong!")

            st.write("Correct answer:", answer)


# -----------------------------
# MEMORY GAME
# -----------------------------

elif game == "🧠 Memory Game":

    st.title("🧠 Memory Game")

    numbers = [1, 2, 3, 4, 5]

    if "memory_number" not in st.session_state:
        st.session_state.memory_number = random.choice(numbers)

    st.info(
        "Remember this number:"
    )

    st.subheader(
        st.session_state.memory_number
    )

    answer = st.number_input(
        "Enter the number you remember",
        min_value=1,
        max_value=5,
        step=1
    )

    if st.button("🧠 Check Memory"):

        st.session_state.games_played += 1

        if answer == st.session_state.memory_number:

            st.success("🎉 Great memory!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ Wrong!")

            st.write(
                "The number was:",
                st.session_state.memory_number
            )

        st.session_state.memory_number = random.choice(numbers)


# -----------------------------
# ROCK PAPER SCISSORS
# -----------------------------

elif game == "✊ Rock Paper Scissors":

    st.title("✊ Rock Paper Scissors")

    choice = st.radio(
        "Choose your move",
        ["✊ Rock", "📄 Paper", "✂️ Scissors"]
    )

    if st.button("⚔️ Play"):

        computer = random.choice([
            "✊ Rock",
            "📄 Paper",
            "✂️ Scissors"
        ])

        st.session_state.games_played += 1

        st.write("Computer:", computer)

        if choice == computer:

            st.info("🤝 Draw!")

        elif (
            (choice == "✊ Rock" and computer == "✂️ Scissors")
            or
            (choice == "📄 Paper" and computer == "✊ Rock")
            or
            (choice == "✂️ Scissors" and computer == "📄 Paper")
        ):

            st.success("🏆 You Win!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ You Lose!")

            play_sound(250, 0.2)


# -----------------------------
# COIN FLIP
# -----------------------------

elif game == "🪙 Coin Flip":

    st.title("🪙 Coin Flip")

    choice = st.radio(
        "Choose",
        ["Heads", "Tails"]
    )

    if st.button("🪙 Flip Coin"):

        result = random.choice([
            "Heads",
            "Tails"
        ])

        st.session_state.games_played += 1

        st.subheader(
            "Result: " + result
        )

        if choice == result:

            st.success("🎉 You Win!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ You Lose!")

            play_sound(250, 0.2)


# -----------------------------
# DICE ROLLER
# -----------------------------

elif game == "🎲 Dice Roller":

    st.title("🎲 Dice Roller")

    if st.button("🎲 Roll Dice"):

        result = random.randint(1, 6)

        st.session_state.games_played += 1

        st.subheader(
            f"🎲 You rolled: {result}"
        )

        play_sound(500, 0.15)


# -----------------------------
# HIGHER OR LOWER
# -----------------------------

elif game == "🔴 Higher or Lower":

    st.title("🔴 Higher or Lower")

    if "hl_number" not in st.session_state:
        st.session_state.hl_number = random.randint(1, 10)

    st.subheader(
        f"Current Number: {st.session_state.hl_number}"
    )

    choice = st.radio(
        "Next number will be:",
        ["Higher", "Lower"]
    )

    if st.button("🎯 Guess"):

        new_number = random.randint(1, 10)

        st.session_state.games_played += 1

        st.write(
            "New Number:",
            new_number
        )

        correct = (
            choice == "Higher"
            and new_number > st.session_state.hl_number
        ) or (
            choice == "Lower"
            and new_number < st.session_state.hl_number
        )

        if correct:

            st.success("🎉 Correct!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("❌ Wrong!")

            play_sound(250, 0.2)

        st.session_state.hl_number = new_number


# -----------------------------
# CLICK CHALLENGE
# -----------------------------

elif game == "🎯 Click Challenge":

    st.title("🎯 Click Challenge")

    st.write(
        "How many times can you click in this session?"
    )

    if st.button("🔥 CLICK ME!"):

        st.session_state.click_score += 1

        play_sound(500, 0.05)

    st.metric(
        "Clicks",
        st.session_state.click_score
    )

    if st.button("🔄 Reset Clicks"):

        st.session_state.click_score = 0

        st.rerun()


# -----------------------------
# REACTION TEST
# -----------------------------

elif game == "⚡ Reaction Test":

    st.title("⚡ Reaction Test")

    st.write(
        "Press START, wait for GO, then press STOP!"
    )

    if st.button("🟢 START"):

        wait_time = random.uniform(2, 5)

        st.info("Wait...")

        time.sleep(wait_time)

        st.session_state.reaction_start = time.time()

        st.session_state.reaction_ready = True

        st.success("🚨 GO!")

    if st.session_state.reaction_ready:

        if st.button("🛑 STOP"):

            reaction = (
                time.time()
                - st.session_state.reaction_start
            )

            st.success(
                f"⚡ Your reaction time: {reaction:.3f} seconds"
            )

            st.session_state.reaction_ready = False

            st.session_state.games_played += 1

            play_sound(900, 0.2)


# -----------------------------
# TARGET CHALLENGE
# -----------------------------

elif game == "🏹 Target Challenge":

    st.title("🏹 Target Challenge")

    st.write(
        "Hit the secret number between 1 and 10!"
    )

    guess = st.number_input(
        "Choose a number",
        min_value=1,
        max_value=10,
        step=1
    )

    if st.button("🏹 Fire!"):

        st.session_state.games_played += 1

        if guess == st.session_state.target_number:

            st.success("🎯 BULLSEYE!")

            st.session_state.wins += 1

            play_sound(1000, 0.2)

            st.session_state.target_number = random.randint(
                1,
                10
            )

        else:

            st.error("❌ Miss!")

            play_sound(250, 0.2)


# -----------------------------
# TIME GUESS
# -----------------------------

elif game == "⏱️ Time Guess":

    st.title("⏱️ Time Guess")

    st.write(
        "Try to guess exactly 5 seconds!"
    )

    if st.button("🟢 START"):

        start = time.time()

        st.write(
            "Wait about 5 seconds, then press STOP."
        )

        st.session_state.time_start = start

    if st.button("🛑 STOP"):

        if "time_start" in st.session_state:

            elapsed = (
                time.time()
                - st.session_state.time_start
            )

            difference = abs(5 - elapsed)

            st.session_state.games_played += 1

            st.write(
                f"You stopped at {elapsed:.2f} seconds."
            )

            if difference < 0.5:

                st.success("🎯 Amazing timing!")

                st.session_state.wins += 1

                play_sound(900, 0.2)

            else:

                st.info(
                    f"You were {difference:.2f} seconds away."
                )


# -----------------------------
# NUMBER MERGE
# -----------------------------

elif game == "🔢 Number Merge":

    st.title("🔢 Number Merge")

    st.write(
        "Pick two numbers and multiply them!"
    )

    a = st.number_input(
        "First Number",
        min_value=1,
        max_value=10,
        step=1
    )

    b = st.number_input(
        "Second Number",
        min_value=1,
        max_value=10,
        step=1
    )

    if st.button("🔢 Merge"):

        result = a * b

        st.success(
            f"{a} × {b} = {result}"
        )

        play_sound(600, 0.15)


# -----------------------------
# TIC TAC TOE
# -----------------------------

elif game == "🟦 Tic-Tac-Toe":

    st.title("🟦 Tic-Tac-Toe")

    st.write(
        f"Current Player: **{st.session_state.tic_turn}**"
    )

    cols = st.columns(3)

    for i in range(9):

        with cols[i % 3]:

            if st.button(
                st.session_state.tic_board[i] or " ",
                key=f"tic{i}"
            ):

                if st.session_state.tic_board[i] == "":

                    st.session_state.tic_board[i] = (
                        st.session_state.tic_turn
                    )

                    if st.session_state.tic_turn == "X":
                        st.session_state.tic_turn = "O"
                    else:
                        st.session_state.tic_turn = "X"

                    st.rerun()

    winning_lines = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    winner = None

    for a, b, c in winning_lines:

        if (
            st.session_state.tic_board[a]
            and
            st.session_state.tic_board[a]
            ==
            st.session_state.tic_board[b]
            ==
            st.session_state.tic_board[c]
        ):

            winner = st.session_state.tic_board[a]

    if winner:

        st.success(
            f"🏆 Player {winner} wins!"
        )

        st.session_state.wins += 1

        play_sound(900, 0.2)

    if st.button("🔄 New Game"):

        st.session_state.tic_board = [""] * 9

        st.session_state.tic_turn = "X"

        st.rerun()


# -----------------------------
# CONNECT FOUR
# -----------------------------

elif game == "🟡 Connect Four":

    st.title("🟡 Connect Four")

    st.info(
        "Simple Connect Four challenge. Choose a column."
    )

    columns = st.columns(7)

    for i in range(7):

        with columns[i]:

            if st.button(
                f"Column {i + 1}",
                key=f"connect{i}"
            ):

                st.session_state.games_played += 1

                st.success(
                    f"🟡 You selected column {i + 1}!"
                )

                play_sound(500, 0.1)

    st.write(
        "Try to create four in a row!"
    )


# -----------------------------
# SNAKE
# -----------------------------

elif game == "🐍 Snake":

    st.title("🐍 Snake")

    st.write(
        "Use your keyboard skills!"
    )

    st.info(
        "This Streamlit version is a simple Snake challenge."
    )

    if "snake_score" not in st.session_state:
        st.session_state.snake_score = 0

    if st.button("🍎 Eat Food"):

        st.session_state.snake_score += 1

        play_sound(700, 0.1)

    st.metric(
        "🐍 Score",
        st.session_state.snake_score
    )

    if st.button("💥 Reset Snake"):

        st.session_state.snake_score = 0

        st.rerun()


# -----------------------------
# PONG
# -----------------------------

elif game == "🏓 Pong":

    st.title("🏓 Pong")

    st.write(
        "Keep the ball alive!"
    )

    if "pong_score" not in st.session_state:
        st.session_state.pong_score = 0

    if st.button("🏓 Hit Ball"):

        st.session_state.pong_score += 1

        play_sound(500, 0.08)

    st.metric(
        "🏓 Score",
        st.session_state.pong_score
    )

    if st.button("🔄 Reset Pong"):

        st.session_state.pong_score = 0

        st.rerun()


# -----------------------------
# SPACE DODGER
# -----------------------------

elif game == "🚀 Space Dodger":

    st.title("🚀 Space Dodger")

    st.write(
        "Dodge the incoming asteroid!"
    )

    asteroid = random.randint(1, 5)

    choice = st.number_input(
        "Choose a position from 1-5",
        min_value=1,
        max_value=5,
        step=1
    )

    if st.button("🚀 Dodge!"):

        st.session_state.games_played += 1

        if choice != asteroid:

            st.success("🚀 You dodged it!")

            st.session_state.wins += 1

            play_sound(900, 0.2)

        else:

            st.error("💥 BOOM! You got hit!")

            play_sound(200, 0.3)


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "🎮 Mini Game Studio • Built with Python & Streamlit"
)