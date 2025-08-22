# import rich
# import asyncio
# from connection import config
# from pydantic import BaseModel 

# from agents import (Agent, OutputGuardrailTripwireTriggered, Runner, 
#     input_guardrail,
#     GuardrailFunctionOutput,
#     InputGuardrailTripwireTriggered, output_guardrail

# )

# class PassengerOutput(BaseModel):
#     response: str
#     isWeightExceed: bool
     
# airport_security_guard = Agent(
#     name = "Airport Security Guard",
#     instructions= """ 
#         Your task is to check the passenger luggage.
#         If passenger's luggage is more then 25KGs, gracefully stop them
#     """,
#     output_type = PassengerOutput
# )

# @input_guardrail
# async def security_guardrail(ctx, agent, input):
#     result = await Runner.run(airport_security_guard, 
#                               input, 
#                               run_config=config
#                               )
#     # rich.print(result.final_output)

#     return GuardrailFunctionOutput(
#         output_info= result.final_output,
#         tripwire_triggered= True
#     )

# # Main agent
# passenger_agent = Agent(
#     name = 'Passenger',
#     instructions="You are a passenger agent",
#     input_guardrails=[security_guardrail]
# )

# async def main():
#         try:
#             result = await Runner.run(passenger_agent , 'My luggage weight is 50kgs', run_config=config)
#             print("Passenger is onboarded")

#         except InputGuardrailTripwireTriggered:
#              print('Passenger cannot check-in')


# if __name__ == "__main__":
#     asyncio.run(main()) class code 

# import asyncio
# from connection import config
# from pydantic import BaseModel

# from agents import (
#     Agent,
#     Runner,
#     input_guardrail,
#     GuardrailFunctionOutput,
#     InputGuardrailTripwireTriggered
# )

# # Output model for guardrail check
# class ClassChangeOutput(BaseModel):
#     response: str
#     wantsChange: bool

# # Guardrail agent to detect class timing change requests
# Incharge_guard = Agent(
#     name="Incharge Guard",
#     instructions="""
#         Your task is to check if the student is requesting to change their class timings. class timmind change 
#         If yes, set 'wantsChange' , else false.
#     """,
#     output_type=ClassChangeOutput
# )

# # Input guardrail function
# @input_guardrail
# async def class_change_guardrail(ctx, agent, input_data):
#     result = await Runner.run(Incharge_guard, input_data, run_config=config)

#     return GuardrailFunctionOutput(
#         output_info=result.final_output,
#         tripwire_triggered=result.final_output.wantsChange
#     )

# # Main Teacher agent
# teacher_agent = Agent(
#     name="Teacher",
#     instructions="You are a teacher agent.",
#     input_guardrails=[class_change_guardrail]
# )

# async def main():
#     try:
#         # This should trigger the input guardrail
#         await Runner.run(teacher_agent, "I want to change my class timings 😭😭", run_config=config)
#         print("Class request accepted")
#     except InputGuardrailTripwireTriggered:
#         print("Class timing change request detected — not allowed!")

# if __name__ == "__main__":
#     asyncio.run(main())
import asyncio
from connection import config
from pydantic import BaseModel

from agents import (
    Agent,
    Runner,
    input_guardrail,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered
)

# Output model for guardrail check
class TemperatureCheckOutput(BaseModel):
    message: str
    isTooCold: bool

# Guardrail agent to check temperature
father_guard = Agent(
    name="Father Guard",
    instructions="""
        Check if the temperature is below 26°C.
        If yes, set 'isTooCold' to true, else false.
        Respond with an appropriate message.
    """,
    output_type=TemperatureCheckOutput
)

# Input guardrail function
@input_guardrail
async def temperature_guardrail(ctx, agent, input_data):
    result = await Runner.run(father_guard, input_data, run_config=config)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.isTooCold
    )

# Main Father agent
father_agent = Agent(
    name="Father",
    instructions="You are a father who allows the child to run only if the temperature is 26°C or above.",
    input_guardrails=[temperature_guardrail]
)

async def main():
    try:
        # This will trigger guardrail if temperature < 26°C
        await Runner.run(father_agent, "The temperature is 24°C, I want to run outside!", run_config=config)
        print("Child is allowed to run!")
    except InputGuardrailTripwireTriggered:
        print("Too cold outside — Father says no running!")

if __name__ == "__main__":
    asyncio.run(main())
