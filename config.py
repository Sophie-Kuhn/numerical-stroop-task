#Numerical Stroop Task Constants
BACKGROUND_COLOR = (0, 0, 0)
FOREGROUND_COLOR = (255, 255, 255)
CANVAS_SIZE = (600, 300)
INITIAL_FIXATION_DURATION_MS = 500  
INTERTRIAL_INTERVAL_DURATION_MS = 300
MAX_RESPONSE_TIME_MS = 2000

CROSS_SIZE = (20, 20)
LINE_WIDTH_CROSS = 4

PHYSICAL_SIZES = [40, 44, 48, 52, 56, 60, 67, 76]
NUMERICAL_VALUES = [1, 2, 3, 4, 7, 8, 9] # we may want to tuple this later
DISTANCES = [0, 1, 2, 5]
# the following is a dict of a list of tuples
# the key is equivalent to the distances and the value to the numeric pairs
# keep we may want to just do (value,value) in range(len(
PAIRS_DICT = {
    0: [(value,value) for value in (NUMERICAL_VALUES)], # we may want to change this to include 5?
    1: [(0,1), (2,3), (4,5), (6,7)],
    2: [(0,2), (1,3), (4,6), (5,7)],
    5: [(0,4), (1,5), (2,6), (3,7)],
    }
