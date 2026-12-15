#Numerical Stroop Task Constants
BACKGROUND_COLOR = (0, 0, 0)
FOREGROUND_COLOR = (255, 255, 255)

INITIAL_FIXATION_DURATION_MS = 500  
INTERTRIAL_INTERVAL_DURATION_MS = 300
MAX_RESPONSE_TIME_MS = 2000
HEADING_SIZE = 40
TEXT_SIZE = 30
FEEDBACK_DURATION_MS = 500

CROSS_SIZE = (20, 20)
LINE_WIDTH_CROSS = 4
DIGIT_OFFSET_PX = 100   # distance of each digit from the screen centre

FEEDBACK_TEXT_SLOW = "Too slow!"
FEEDBACK_COLOR_SLOW = (255, 165, 0)
FEEDBACK_TEXT_CORRECT = "Correct!"
FEEDBACK_COLOR_CORRECT = (0, 255, 0)
FEEDBACK_TEXT_INCORRECT = "Wrong!"
FEEDBACK_COLOR_INCORRECT = (255, 0, 0)

# Pairs by distance (Table 1 of Dadon & Henik, 2017). Distance 0 = neutral.
NUM_PAIRS = {
    0: [(1,1), (2,2), (3,3), (4,4),
        (6,6), (7,7), (8,8), (9,9)],
    1: [(1,2), (3,4), (6,7), (8,9)],
    2: [(1,3), (2,4), (6,8), (7,9)],
    5: [(1,6), (2,7), (3,8), (4,9)]
    }

PHYS_PAIRS = {
    0: [(40,40), (44,44), (48,48), (52,52),
        (56,56), (60,60), (67,67), (76,76)],
    1: [(40,44), (48,52), (56,60), (67,76)],
    2: [(40,48), (44,52), (56,67), (60,76)],
    5: [(40,56), (44,60), (48,67), (52,76)]
    }

# Task : between participants. Proportion (N25/N75) : intra-participant, order counterbalanced.
def design_for_subject(subject_id):
    task = "physical" if subject_id % 2 == 1 else "numerical"
    order = ("N25", "N75") if ((subject_id - 1) // 2) % 2 == 0 else ("N75", "N25")
    return task, order

# Number of trials of conditions in each block
# Practice is N25
BLOCK_COUNTS = {
    "practice":{"congruent": 6, "incongruent": 6, "neutral": 4},
    "N25": {"congruent": 96, "incongruent": 96, "neutral": 64},
    "N75": {"congruent": 32, "incongruent": 32, "neutral": 192},
}
