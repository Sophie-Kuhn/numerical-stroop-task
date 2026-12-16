# numerical-stroop-task
final group project for Experimental Approach course in CogSUP M1
group members: Marion Crovisier-Landau, Joya Fadel, Sophie Kuhn, Murad Mastrouk

# Aim and questions of the paper
_psychological construct studied: control/inhibition of automatic processing_

(1) Can previous findings regarding top-down control adjustment be generalized to tasks that involve processing of magnitudes and in which there is more than one stimulus (and more than one conflict) presented at a time? 
(2) Are control adjustment mechanisms limited to the most automatically processed dimension? 
(3) What is the relationship between control adjustment mechanisms and the informational and task conflicts?

1st set of findings from color/word Stroop task : 
   - Reaction Time (RT) for incongruent trials > RT for neutral trials > RT for congruent trials. congruency effect = RT incongruent - RT congruent.
   - when proportion of non-conflicting trials (neutral+congruent) rises, congruency effect rises. the rise affects expectations.
BUT color/word Stroop task has only one stimulus, and the act of reading is more automatic than naming a color.
=> first question of the paper: what happens with more stimuli, and with a process other than reading, i.e. with the numerical Stroop task ? Do we get the same 2 findings ?

2nd set of findings from color/word Stroop task:
informational conflict (e.g. conflict between the word and the ink color) can be measured through : interference effect = RT incongruent trials - RT neutral trials
task conflict (e.g. reading the word vs naming font color) : the facilitation effect = RT neutral trials (which do not consist of a word, therefore no conflict) - RT congruent trials
  - when conflict is not expected, it is harder to resolve both conflicts: interference effect rises and facilitation effect decreases (or even reverses - congruent trial RT > neutral trial RT).
BUT reading is more automatic than naming color; what happens if both aspects of the stimulus are processed automatically?
=> second question of the paper: how are the task and informational conflicts affected by changes in control adjustment in the numerical Stroop task ?


# Numerical stroop task and design of the two experiments

physical task: compare the size of the numbers and decide which is larger
numerical task: compare the value of the numbers and decide which is larger

Congruent trials = smallest number appears the smallest size
Incongruent trials = smallest number appears larger than the numerically larger number
Neutral trials = either only the size varies with the same number shown twice, or the value varies with 2 numbers of the same size

Point of attention : need to equalize numerical & physical tasks in respect of difficulty by BALANCING the nbr of stimulus possibilities. (to avoid issue from Borgmann et al. trial) i.e. use as many different sizes as different numbers?

Experiment 1: Manipulating the proportion of neutral trials
   Design:
- one block with 75% of neutral trials, 12.5% of incongruent trials, 12.5% of congruent trials
- one block with 25% of neutral trials, 37.5% of incongruent trials, 37.5% of congruent trials
- participants randomly allocated to either numerical or physical task + either 75% neutral or 25% neutral conditions.
    
- three numerical distances (1, 2, and 5), created using the numbers 1–9 except number 5.
- each distance has four possible number pairs as a result of each number appearing only once for each distance (see Table 1 in paper).
- similar to the numerical dimension, three physical distances (1, 2, and 5), created using eight physical sizes. The physical sizes used follow Cohen-Kadosh et al.’s (2008) work and were chosen so that RTs to all the pairs of physical sizes for a given distance were equal. Each distance had four possibilities and each physical size appeared once for each distance (see Table 1).
- Each digit and physical size appeared an equal number of times on the left and on the right.
  
(why manipulate only neutral trials? best way to study both task and informational conflict, and to avoid having a different number of congruent/incongruent trials in each block that may affect the results/interpretation of the 2 conflicts)

- trial begins with + sign as fixation point at the center of the screen for 500ms. Then a pair of digits appear in center until participants responds or 2.000 ms pass. (remember T.Collins said last friday that this threshold creates a pbl for analysis. keep it ?). Press P if right stimulus is bigger and Q if left stimulus is bigger (maybe we could use F and J instead as seen during this course?). After responding, blank screen for 300ms and the next trial.
   
   Procedure: 
         - practice block of 16 trials --> 1,600 test trials (four blocks of 400 trials each, with short breaks in between)

   Results 1:
      - larger interference effect in the mostly neutral block compared to the minimally neutral block
      - did not find control adjustment for the task conflict: there was a similar facilitation effect in the mostly neutral block and the minimally neutral block

Experiment 2: Manipulating the proportion of congruent-to-incongruent trials

- one block of 75% of congruent trials, 12.5% of incongruent trials, 12.5% of neutral trials
- one block of 25% of congruent trials, 37.5% of incongruent trials, 37.5% of neutral trials
- participants randomly assigned to either physical or numerical task + either 75% cong. or 25% cong.

  Results 2:
     - similar to Exp. 1 (larger interference effect in the mostly congruent block compared to the minimally congruent block, similar facilitation effect in the mostly congruent block and the minimally congruent block) BUT significant facilitation in the mostly congruent block compared to the minimally congruent block.
     - Potential explanations proposed:
       --> potential effect of differential practice because cong. + incong. trials are not equal in experiment 2
       --> neutral trials here = no task conflict and no informational conflict. In contrast, manipulating congruent trials meant manipulating the task conflict (but not informational conflict) --> different expectation 

# Installations

Python 3.13.15. Install the packages:

    pip install -r requirements.txt

Tested with expyriment 1.0.1, pandas 3.0.5 and matplotlib 3.11.1.
No stimulus files are needed: the digits are drawn by Expyriment.
