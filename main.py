from classes.Agent import Agent
from classes.Mission import Mission
from classes.IntelTools import IntelTools
from classes.report import Report
from classes.mossion_control import MissionControl


agent_1 = Agent("shem", 5)
agent_1.report()
get_mission = Mission("Apolo", "japan")
get_assign = get_mission.assign(agent_1)
get_brief = get_mission.brief()
clearance = agent_1.set_clearance_level(agent_1.get_clearance_level())
sent_massages = IntelTools.encrypt_message("they are bad people")
print_the_massage = IntelTools.log_transmission(agent_1.code_name, sent_massages)
new_agent = Agent("unit", 5)
the_report = Report("good", 4, new_agent.code_name)
the_mission_control = MissionControl.analyze_report(the_report)
the_transmission = IntelTools.log_transmission(new_agent.code_name, the_report.summary)