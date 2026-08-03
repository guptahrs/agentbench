Current Problem

Evalution if Ai Agent is difficult.
every company write own framwork.
formate of task is different.
verification process is different. 
automation process is difucult.


Solution:- 

↓

AgentBench

↓

Task

↓

Runner

↓

Workspace

↓

Verifier

↓

Score

---------------------------------------------

Task

↓

Runner

↓

Workspace

↓

Verifier

↓

Score



--------->
1. Task 

|-- instruction.md

|-- workspace/

|-- expected/

|-- verifier.py

--------->
2. Runner

Load

↓

Copy

↓

Execute

↓

Verify

↓

Result

--------->
3. Verifier

TextVerifier

JsonVerifier

PytestVerifier

GitVerifier

DockerVerifier

ApiVerifier , ETC

