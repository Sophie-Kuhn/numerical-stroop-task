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

# explicit lists of distances (including reversed pairs)
NUMERICAL_LIST_DISTANCE_0 = [[1,1], [2,2], [3,3], [4, 4], [6,6], [7,7], [8,8], [9,9]]
NUMERICAL_LIST_DISTANCE_1 = [[1,2], [3,4], [6,7], [8, 9], [2,1], [4,3], [7,6], [9,8]]
NUMERICAL_LIST_DISTANCE_2 = [[1,3], [2,4], [6,8], [7, 9], [3,1], [4,2], [8,6], [9,7]]
NUMERICAL_LIST_DISTANCE_5 = [[1,6], [2,7], [3,8], [4, 9], [6,1], [7,2], [8,3], [9,4]]

FONT_SIZE_LIST_DISTANCE_0 = [[40,40], [44,44], [48,48], [52,52], [56,56],[60,60], [67,67],[76,76]]
FONT_SIZE_LIST_DISTANCE_1 = [[40,44], [48,52], [56,60], [67,76], [44,40],[52,48], [60,56],[76,67]]
FONT_SIZE_LIST_DISTANCE_2 = [[40,48], [44,52], [56,67], [60,76], [48,40],[52,44], [67,56],[76,60]]
FONT_SIZE_LIST_DISTANCE_5 = [[40,56], [44,60], [48,67], [52,76], [56,40],[60,44], [67,48],[76,52]]
