import streamlit as st
import math

# --- Page Configuration ---
st.set_page_config(page_title="You Can't Win", page_icon="🤖")

# --- Custom CSS for Colorful 3x3 Grid (FIXED) ---
st.markdown("""
    <style>
    /* Styling the buttons to be big colorful squares */
    .stButton > button {
        width: 100% !important;
        height: 100px !important;
        font-size: 40px !important;
        font-weight: bold !important;
        border-radius: 10px !important;
        border: 3px solid #4CAF50 !important;
        background-color: #1E1E1E !important;
        color: #00FF00 !important;
        margin-bottom: 10px;
    }
    /* Change color when you hover */
    .stButton > button:hover {
        border-color: #FF4B4B !important;
        color: #FF4B4B !important;
    }
    /* Title styling */
    h1 {
        text-align: center;
        color: #FF4B4B;
        font-family: 'Courier New', Courier, monospace;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Game Logic ---

def check_winner(board):
    win_combinations = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in win_combinations:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return "Tie" if None not in board else None

def minimax(board, is_maximizing):
    res = check_winner(board)
    if res == 'O': return 1
    if res == 'X': return -1
    if res == 'Tie': return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] is None:
                board[i] = 'O'
                score = minimax(board, False)
                board[i] = None
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] is None:
                board[i] = 'X'
                score = minimax(board, True)
                board[i] = None
                best_score = min(score, best_score)
        return best_score

def get_best_move():
    best_score = -math.inf
    move = None
    for i in range(9):
        if st.session_state.board[i] is None:
            st.session_state.board[i] = 'O'
            score = minimax(st.session_state.board, False)
            st.session_state.board[i] = None
            if score > best_score:
                best_score = score
                move = i
    return move

# --- State Management ---
if 'board' not in st.session_state:
    st.session_state.board = [None] * 9
if 'winner' not in st.session_state:
    st.session_state.winner = None

def handle_click(idx):
    if st.session_state.board[idx] is None and not st.session_state.winner:
        st.session_state.board[idx] = 'X'
        st.session_state.winner = check_winner(st.session_state.board)
        # Bot move (O)
        if not st.session_state.winner:
            bot_idx = get_best_move()
            if bot_idx is not None:
                st.session_state.board[bot_idx] = 'O'
                st.session_state.winner = check_winner(st.session_state.board)

def reset_game():
    st.session_state.board = [None] * 9
    st.session_state.winner = None

# --- UI Layout ---
st.title("🚫 YOU CAN'T WIN")
st.write("<p style='text-align: center;'>Try your best, human. You go first (X).</p>", unsafe_allow_html=True)

# Grid Layout
_, center_col, _ = st.columns([1, 2, 1])
with center_col:
    for r in range(3):
        cols = st.columns(3)
        for c in range(3):
            idx = r * 3 + c
            val = st.session_state.board[idx]
            label = val if val else " "
            cols[c].button(label, key=f"sq_{idx}", on_click=handle_click, args=(idx,))

# Result Messaging
if st.session_state.winner:
    st.markdown("---")
    if st.session_state.winner == "O":
        st.error("## BOT WINS! 😂 LOL!")
        st.write("### Try again... if you dare.")
        st.snow() # Fun losing effect
    elif st.session_state.winner == "Tie":
        st.info("## A Draw! You survived... for now.")
    
    st.button("Reset Challenge", on_click=reset_game, type="primary")