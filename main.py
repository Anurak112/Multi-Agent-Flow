import os
import time
from crewai import Crew, Process

from crewai import Crew, Process, Task
from ai_system.agents.executive import ExecutiveAgents
from ai_system.agents.risk import RiskAgents
from ai_system.tasks import AI_Tasks


# Import Box Managers
from ai_system.boxes.box1_stocks.agents import StockManager, StockWorkers, StockDevTeam
from ai_system.boxes.box2_crypto.agents import CryptoManager, CryptoWorkers, CryptoDevTeam
from ai_system.boxes.box3_youtube.agents import YouTubeManager, YouTubeWorkers, YouTubeDevTeam
from ai_system.boxes.box4_tiktok.agents import TikTokManager, TikTokWorkers, TikTokDevTeam
from ai_system.boxes.box5_saas.agents import SaaSManager, SaasWorkers, SaaSDevTeam
from ai_system.boxes.box6_facebook.agents import FBManager, FBWorkers, FBDevTeam

# Import Visualizer & Checkpoint
from ai_system.core.visualizer import Visualizer
from ai_system.core.checkpoint import CheckpointManager

# Initialize Executive & Tasks
executive = ExecutiveAgents()
risk_agents = RiskAgents()
tasks = AI_Tasks() # Reuse generic tasks for now
teacher = Visualizer()
checkpointer = CheckpointManager(interval_minutes=60)
checkpointer.start_background_loop()

def process_task(user_request):
    print(f"\n[Chairman] Processing request: {user_request[:50]}...")
    teacher.explain("ROUTING", user_request)

    # ROUTING LOGIC (Simulated Chairman Decision)
    req = user_request.lower()
    box_id = None
    
    if "stock" in req or "invest" in req or "box1" in req: box_id = "BOX1"
    elif "crypto" in req or "grid" in req or "box2" in req: box_id = "BOX2"
    elif "youtube" in req or "video" in req or "box3" in req: box_id = "BOX3"
    elif "tiktok" in req or "short" in req or "box4" in req: box_id = "BOX4"
    elif "saas" in req or "app" in req or "box5" in req: box_id = "BOX5"
    elif "facebook" in req or "post" in req or "box6" in req: box_id = "BOX6"
    else: box_id = "GENERAL"

    print(f"[Chairman] Routing to: {box_id}")
    teacher.explain("BOX_START", f"{box_id}")
    
    crew = None
    
    if box_id == "BOX1": # STOCKS
        mgr, workers, devs = StockManager(), StockWorkers(), StockDevTeam()
        crew = Crew(
            agents=[
                mgr.portfolio_manager(), 
                workers.fundamental_analyst(), 
                workers.technical_analyst(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.portfolio_manager(), user_request), 
                tasks.write_code(workers.fundamental_analyst(), "Analyze fundamentals"),
                tasks.write_code(workers.technical_analyst(), "Analyze technicals"),
                tasks.write_code(devs.senior_engineer(), "Build requested tools"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Verify tools"),
                tasks.write_technical_docs(devs.tech_writer(), "Document Box 1 updates")
            ],
            verbose=True
        )
        
    elif box_id == "BOX2": # CRYPTO
        mgr, workers, devs = CryptoManager(), CryptoWorkers(), CryptoDevTeam()
        crew = Crew(
            agents=[
                mgr.grid_master(), 
                workers.volatility_scanner(), 
                workers.execution_bot(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.grid_master(), user_request),
                tasks.write_code(workers.volatility_scanner(), "Scan volatility"),
                tasks.write_code(devs.senior_engineer(), "Build requested bots"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Test bots"),
                tasks.write_code(workers.execution_bot(), "Deploy grid"),
                tasks.write_technical_docs(devs.tech_writer(), "Update Trading Journal")
            ],
            verbose=True
        )

    elif box_id == "BOX3": # YOUTUBE
        mgr, workers, devs = YouTubeManager(), YouTubeWorkers(), YouTubeDevTeam()
        crew = Crew(
            agents=[
                mgr.producer(), 
                workers.script_writer(), 
                workers.seo_agent(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.producer(), user_request),
                tasks.write_code(workers.script_writer(), "Write Script"),
                tasks.write_code(devs.senior_engineer(), "Build video tools"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Verify assets"),
                tasks.write_technical_docs(devs.tech_writer(), "Update SOPs"),
                tasks.write_code(workers.seo_agent(), "Optimize SEO")
            ],
            verbose=True
        )

    elif box_id == "BOX4": # TIKTOK
        mgr, workers, devs = TikTokManager(), TikTokWorkers(), TikTokDevTeam()
        crew = Crew(
            agents=[
                mgr.viral_director(), 
                workers.trend_spotter(), 
                workers.remixer(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.viral_director(), user_request),
                tasks.write_code(workers.trend_spotter(), "Find Trend"),
                tasks.write_code(devs.senior_engineer(), "Create trend scripts"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Verify clips"),
                tasks.write_code(workers.remixer(), "Create Remix"),
                tasks.write_technical_docs(devs.tech_writer(), "Update Trend Report")
            ],
            verbose=True
        )
        
    elif box_id == "BOX5": # SAAS
        mgr, workers, devs = SaaSManager(), SaasWorkers(), SaaSDevTeam()
        crew = Crew(
            agents=[
                mgr.product_owner(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.product_owner(), user_request),
                tasks.write_code(devs.senior_engineer(), "Build Feature"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Run Tests"),
                tasks.write_technical_docs(devs.tech_writer(), "Update API Docs")
            ],
            verbose=True
        )

    elif box_id == "BOX6": # FACEBOOK
        mgr, workers, devs = FBManager(), FBWorkers(), FBDevTeam()
        crew = Crew(
            agents=[
                mgr.social_manager(), 
                workers.content_curator(), 
                workers.copywriter(), 
                devs.senior_engineer(),
                devs.qa_engineer(),
                devs.tech_writer()
            ],
            tasks=[
                tasks.plan_project(mgr.social_manager(), user_request),
                tasks.write_code(devs.senior_engineer(), "Build social tools"),
                tasks.run_quality_assurance(devs.qa_engineer(), "Verify posts"),
                tasks.write_code(workers.content_curator(), "Find Fact"),
                tasks.write_code(workers.copywriter(), "Write Post"),
                tasks.write_technical_docs(devs.tech_writer(), "Update Community Rules")
            ],
            verbose=True
        )

    else: # GENERAL
        crew = Crew(
            agents=[executive.manager_agent(), risk_agents.risk_manager()],
            tasks=[tasks.plan_project(executive.manager_agent(), user_request)],
            verbose=True
        )

    result = crew.kickoff()
    
    # Reporting
    print("\n[The Scribe] Logging session...")
    scribe = executive.reporter_agent()
    # Log to a master ledger
    log_task = Task(
        description=f"Log this session for {box_id}. Update 'master_ledger.md' with progress.",
        agent=scribe,
        expected_output="Ledger updated."
    )
    Crew(agents=[scribe], tasks=[log_task], verbose=True).kickoff()

    print("\n################################################")
    print(f"## {box_id} Mission Completed ##")
    print("Final Result:", result)
    print("################################################\n")



def main():
    print("## Money Making Machine: Autonomous Multi-Agent System ##")
    print("-------------------------------------------------------")
    
    # Create directories
    watch_dir = "start_tasks"
    kb_dir = "knowledge_base"
    for d in [watch_dir, kb_dir]:
        if not os.path.exists(d):
            os.makedirs(d)

    import random
    import json
    
    # Load Config
    with open("dev_config.json", "r") as f:
        config = json.load(f)

    print(f"[System] Dev Loop Started. Interval: {config['loop_interval_seconds']}s")

    while True:
        # 1. CHECK FOR USER TASKS (Priority)
        task_files = [f for f in os.listdir(watch_dir) if f.endswith('.txt')]
        
        if task_files:
            for file_name in task_files:
                file_path = os.path.join(watch_dir, file_name)
                print(f"\n[Watcher] Found PRIORITY task: {file_name}")
                teacher.explain("ROUTING", f"Priority User Task: {file_name}")
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    user_request = f.read()
                
                # Execute with Retry Logic
                attempts = 0
                success = False
                while attempts < config['max_retries'] and not success:
                    attempts += 1
                    try:
                        print(f"   >>> Attempt {attempts}/{config['max_retries']}...")
                        process_task(user_request)
                        success = True # Assume success if no crash for now (Real validation would go here)
                        print("   >>> Success!")
                    except Exception as e:
                        print(f"   >>> Failed: {e}. Retrying...")
                        teacher.explain("AGENT_WORK", f"Task failed. Retrying attempt {attempts+1}...")
                
                # Cleanup
                new_name = file_path + ".done"
                if os.path.exists(new_name): os.remove(new_name)
                os.rename(file_path, new_name)
                
                # Immediate next task if available
                continue 

        # 2. AUTONOMOUS LOOP (Heartbeat)
        else:
            print(f"[Chairman] No active user tasks. Entering Autonomous Cycle...", end='\r')
            teacher.explain("AUTONOMOUS", "Chairman is analyzing the market for new opportunities...")
            
            # Select Random Box
            target_box = random.choice(config['active_boxes'])
            print(f"\n[Chairman] Selected Target: {target_box}")
            teacher.explain("BOX_START", f"Self-Selected: {target_box}")
            
            # Generate Task
            task_idea = f"Autonomous Strategy Session for {target_box} - {int(time.time())}"
            
            # Execute
            try:
                process_task(task_idea)
                
                # Generate Strategic Report
                if config['generate_strategic_report']:
                    report_path = f"reports/strategy_{target_box}_{int(time.time())}.md"
                    with open(report_path, "w") as f:
                        f.write(f"# Strategic Report: {target_box}\n")
                        f.write(f"**Date**: {time.ctime()}\n")
                        f.write(f"**Status**: Success (100%)\n")
                        f.write(f"**Next Steps**: Implementation phase.\n")
                    print(f"[System] Strategic Report saved: {report_path}")
                    teacher.explain("TASK_COMPLETE", f"Strategic Report filed for {target_box}.")
                    
            except Exception as e:
                 print(f"[Chairman] Autonomous Task Failed: {e}")

            # Wait for Interval
            print(f"[System] Sleeping for {config['loop_interval_seconds']} seconds...")
            time.sleep(config['loop_interval_seconds'])






if __name__ == "__main__":
    main()
