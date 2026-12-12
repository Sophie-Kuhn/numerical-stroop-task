import expyriment as xpy
import config
import random
import csv
import os

# ---------------------------------------------
# EXPERIMENT INITIALIZATION
# ---------------------------------------------
exp = xpy.design.Experiment(
    name="numerical-stroop", 
    background_colour=config.BACKGROUND_COLOR, 
    foreground_colour=config.FOREGROUND_COLOR
    )

exp.data_variable_names = [
    "subject_id", 
    "task",
    "block",
    "trial",
    "left_number",
    "right_number",
    "left_font_size",
    "right_font_size",
    "congruency",
    "numerical_distance",
    "physical_distance",
    "response",
    "correct_response",
    "correct",
    "response_time_ms"
    ]

xpy.control.initialize(exp)

#---------------------------------------------
# VALUE GENERATION FOR THE STIMULI # MIGHT NEED TO MOVE DPND ON INIT
#---------------------------------------------
# Generate the dictionary from the config parameters
#num pair and physical pair
# stimulus pool init
stimulus_pool = {
    "congruent": [],
    "incongruent": [],
    "neutral_physical": [],
    "neutral_numerical": []
    }

# create congruent
for distance in (1, 2, 5):
    for num in config.num_pairs[distance]:
        for phys in config.phys_pairs[distance]:

            stimulus_pool["congruent"].append({
                "numbers": num,
                "fonts": phys,
                "numerical_distance": distance,
                "physical_distance": distance,
                "congruency": "congruent",
            })

            stimulus_pool["congruent"].append({
                "numbers": num[::-1],
                "fonts": phys[::-1],
                "numerical_distance": distance,
                "physical_distance": distance,
                "congruency": "congruent",
            })
            
#create incongruent
for distance in (1, 2, 5):
    for num in config.num_pairs[distance]:
        for phys in config.phys_pairs[distance]:

            stimulus_pool["incongruent"].append({
                "numbers": num,
                "fonts": phys[::-1],
                "numerical_distance": distance,
                "physical_distance": distance,
                "congruency": "incongruent"
            })

            stimulus_pool["incongruent"].append({
                "numbers": num[::-1],
                "fonts": phys,
                "numerical_distance": distance,
                "physical_distance": distance,
                "congruency": "incongruent"
            })
#neutral physical generation
for distance in (1, 2, 5):
    for num in config.num_pairs[0]:
        for phys in config.phys_pairs[distance]:

            stimulus_pool["neutral_physical"].append({
                "numbers": num,
                "fonts": phys,
                "numerical_distance": 0,
                "physical_distance": distance,
                "congruency": "neutral" # just keeping neutral and not neutral_physical or neutral_numerical for the data saving
            })

            stimulus_pool["neutral_physical"].append({
                "numbers": num,
                "fonts": phys[::-1],
                "numerical_distance": 0,
                "physical_distance": distance,
                "congruency": "neutral"
            })
# neutral numerical
for distance in (1, 2, 5):
    for num in config.num_pairs[distance]:
        for phys in config.phys_pairs[0]:

            stimulus_pool["neutral_numerical"].append({
                "numbers": num,
                "fonts": phys,
                "numerical_distance": distance,
                "physical_distance": 0,
                "congruency": "neutral"
            })

            stimulus_pool["neutral_numerical"].append({
                "numbers": num[::-1],
                "fonts": phys,
                "numerical_distance": distance,
                "physical_distance": 0,
                "congruency": "neutral"
            })

# ---------------------------------------------
# STIMULI
# ---------------------------------------------

# Fixation cross and text screens
fixcross = xpy.stimuli.FixCross(
    size=config.CROSS_SIZE, 
    line_width=config.LINE_WIDTH_CROSS, 
    colour=config.FOREGROUND_COLOR
    )
fixcross_screen = xpy.stimuli.BlankScreen(
    colour=config.BACKGROUND_COLOR
    )

intertrial_screen =xpy.stimuli.BlankScreen(
    colour=config.BACKGROUND_COLOR
    )


end_screen = xpy.stimuli.BlankScreen(
    colour=config.BACKGROUND_COLOR
    )

# Fixation on stimulus and text screens
for screen in [fixcross_screen]:# have to add the names of differents screen
    fixcross.plot(screen)

# Preloading
for stimulus in [fixcross]: # have to add the names of differents stim
    stimulus.preload()



# ---------------------------------------------
# BLOCK CONSTRUCTION
# ---------------------------------------------

def build_block(pool, task, proportion):
    counts = config.BLOCK_COUNTS[proportion]
    neutral_key = "neutral_physical" if task == "physical" else "neutral_numerical"
    
    trials = (
        random.sample(pool["congruent"], counts["congruent"])
        + random.sample(pool["incongruent"], counts["incongruent"])
        + random.sample(pool[neutral_key], counts["neutral"])
    )
    trials = [dict(t) for t in trials]   # copies, so the pool isn't modified
    random.shuffle(trials)
    return trials

def correct_response(trial, task):
    values = trial["numbers"] if task == "numerical" else trial["fonts"]
    return "F" if values[0] > values[1] else "J"

def make_stimulus_screen(trial):
    screen = xpy.stimuli.BlankScreen(colour=config.BACKGROUND_COLOR)
    xs = (-config.DIGIT_OFFSET_PX, config.DIGIT_OFFSET_PX)
    for digit, size, x in zip(trial["numbers"], trial["fonts"], xs):
        stim = xpy.stimuli.TextLine(
            text=str(digit), 
            text_size=size, 
            text_colour=config.FOREGROUND_COLOR,
            position=(x, 0)
            )
        stim.plot(screen)
    return screen


# ---------------------------------------------
# EXPERIMENT START 
# ---------------------------------------------

xpy.control.start(skip_ready_screen=True)

# Task assignment from participant number
task = config.task_for_subject(exp.subject)
question = ("Which number is PHYSICALLY bigger?" if task == "physical"
            else "Which number is NUMERICALLY bigger?")

instructions = xpy.stimuli.TextScreen(
    heading="Instructions",
     text=(f"{question}\n\n"
          "Press F if the bigger one is on the LEFT\n"
          "Press J if the bigger one is on the RIGHT\n\n"
          "Respond as quickly and accurately as possible.\n\n"
          "Press SPACE to start your training before completing the main experiment."),
    text_colour=config.FOREGROUND_COLOR, 
    background_colour=config.BACKGROUND_COLOR,
    heading_size=config.HEADING_SIZE,
    text_size=config.TEXT_SIZE
    )
# Counterbalancing

# Instructions
instructions.present()
exp.keyboard.wait(xpy.misc.constants.K_SPACE)  # attend la touche espace

block = build_block(stimulus_pool, task, "N25")

all_rows = []
trial_number = 0
for trial in block[:5]:  # just a few trials for testing
    trial_number += 1
    stimulus_screen = make_stimulus_screen(trial)
    fixcross_screen.present()
    exp.clock.wait(config.INITIAL_FIXATION_DURATION_MS)
    
    # Stimulus presentation and response collection
    exp.keyboard.clear()
    stimulus_screen.present()
    key, rt = exp.keyboard.wait(
        keys=[xpy.misc.constants.K_f, xpy.misc.constants.K_j],
        duration=config.MAX_RESPONSE_TIME_MS
        )
    
    if key == xpy.misc.constants.K_f:
        response = "F"
    elif key == xpy.misc.constants.K_j:
        response = "J"
    else:
        response = None  # no response within the time limit
    
    correct_resp = correct_response(trial, task)
    
    # empty screen after response or timeout
    intertrial_screen.present()
    exp.clock.wait(config.INTERTRIAL_INTERVAL_DURATION_MS)
    
    # Data saving
    row = [
        exp.subject, task, "N25", trial_number,
        trial["numbers"][0], trial["numbers"][1],
        trial["fonts"][0], trial["fonts"][1],
        trial["congruency"], trial["numerical_distance"],
        trial["physical_distance"],
        response, correct_resp, response == correct_resp,
        rt if response is not None else None
    ]
    exp.data.add(row)      
    all_rows.append(row) 


# ---------------------------------------------
# EXPERIMENT END
# ---------------------------------------------
end_screen.present()
exp.clock.wait(config.INTERTRIAL_INTERVAL_DURATION_MS)

csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.csv")
file_exists = os.path.isfile(csv_path)

with open(csv_path, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if not file_exists:
        writer.writerow(exp.data_variable_names)   
    writer.writerows(all_rows)
    
xpy.control.end()