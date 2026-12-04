import expyriment as xpy
import config

# ---------------------------------------------
# EXPERIMENT INITIALIZATION
# ---------------------------------------------
exp = xpy.design.Experiment(
    name="numerical-stroop", 
    background_colour=config.BACKGROUND_COLOR, 
    foreground_colour=config.FOREGROUND_COLOR
    )

exp.data_variable_names = [
    "condition", 
    "trial", 
    "isi_ms", 
    "frame_ms", 
    "response", 
    "group_response", 
    "key", 
    "rt_ms"
    ]
xpy.control.initialize(exp)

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

instructions = xpy.stimuli.TextScreen(
    heading="Numerical stroop", 
    text="Keep your eyes on the central cross.\n\nWhich one is the bigger ?\n\nLEFT = F \nRIGHT = J\n\nPress SPACE to start."
    )

end_screen = xpy.stimuli.BlankScreen(
    colour=config.BACKGROUND_COLOR
    )

# Fixation on stimulus and text screens
for screen in [fixcross_screen, instructions]:# have to add the names of differents screen
    fixcross.plot(screen)

# Preloading
for stimulus in [fixcross]: # have to add the names of differents stim
    stimulus.preload()



# ---------------------------------------------
# BLOCK CONSTRUCTION
# ---------------------------------------------




# ---------------------------------------------
# EXPERIMENT START 
# ---------------------------------------------

xpy.control.start(skip_ready_screen=True)

# Counterbalancing

# Instructions
instructions.present()
exp.keyboard.wait(xpy.misc.constants.K_SPACE)  # attend la touche espace


# Trial presentation
fixcross_screen.present()
exp.clock.wait(config.INITIAL_FIXATION_DURATION_MS)

# Response collection

# Intertrial interval
intertrial_screen.present()
exp.clock.wait(config.INTERTRIAL_INTERVAL_DURATION_MS )

# Data saving


# ---------------------------------------------
# EXPERIMENT END
# ---------------------------------------------
end_screen.present()
exp.clock.wait(config.INTERTRIAL_INTERVAL_DURATION_MS)

xpy.control.end()