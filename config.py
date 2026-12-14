#Numerical Stroop Task Constants
BACKGROUND_COLOR = (0, 0, 0)
FOREGROUND_COLOR = (255, 255, 255)
CANVAS_SIZE = (600, 300)
INITIAL_FIXATION_DURATION_MS = 500  
INTERTRIAL_INTERVAL_DURATION_MS = 300
MAX_RESPONSE_TIME_MS = 2000
HEADING_SIZE = 40
TEXT_SIZE = 30

CROSS_SIZE = (20, 20)
LINE_WIDTH_CROSS = 4
DIGIT_OFFSET_PX = 100   # distance of each digit from the screen centre


PHYSICAL_SIZES = [40, 44, 48, 52, 56, 60, 67, 76]
NUMERICAL_VALUES = [1, 2, 3, 4, 6, 7, 8, 9] # we may want to tuple this later
DISTANCES = [0, 1, 2, 5]
# the following is a dict of a list of tuples
# the key is equivalent to the distances and the value to the numeric pairs
# Im such a chud, I just replaced it with explicit tables
# there are ways to generate this w code, its not worth it for our context
num_pairs = {
    0: [(1,1), (2,2), (3,3), (4,4),
        (6,6), (7,7), (8,8), (9,9)],
    1: [(1,2), (3,4), (6,7), (8,9)],
    2: [(1,3), (2,4), (6,8), (7,9)],
    5: [(1,6), (2,7), (3,8), (4,9)]
    }

phys_pairs = {
    0: [(40,40), (44,44), (48,48), (52,52),
        (56,56), (60,60), (67,67), (76,76)],
    1: [(40,44), (48,52), (56,60), (67,76)],
    2: [(40,48), (44,52), (56,67), (60,76)],
    5: [(40,56), (44,60), (48,67), (52,76)]
    }

# Task is derived from the participant number: odd -> physical, even -> numerical
def task_for_subject(subject_id):
    return "physical" if subject_id % 2 == 1 else "numerical"

# Number of trials of conditions in each block
# Practice is N25
BLOCK_COUNTS = {
    "practice":{"congruent": 6, "incongruent": 6, "neutral": 4},
    "N25": {"congruent": 96, "incongruent": 96, "neutral": 64},
    "N75": {"congruent": 32, "incongruent": 32, "neutral": 192},
}

def block_order_for_subject(subject_id):
    return ["N25", "N75"] if ((subject_id - 1) // 2) % 2 == 0 else ["N75", "N25"]