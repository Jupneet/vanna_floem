from vanna_app.vanna_service import MyVanna
import os
from dotenv import load_dotenv  

load_dotenv()

# vn = MyVanna(config={'api_key': os.getenv("OPENAI_API_KEY"), 'model': 'gpt-4o-mini'})
vn = MyVanna(config={'api_key': os.getenv("GEMINI_API_KEY"), 'model': os.getenv("GEMINI_MODEL")})
vn.connect_to_postgres(host=os.getenv("PG_HOST"), dbname=os.getenv("PG_DATABASE"), user=os.getenv("PG_USER"), password=os.getenv("PG_PASSWORD"), port=os.getenv("PG_PORT"))
# df = vn.run_sql("SELECT * FROM INFORMATION_SCHEMA.COLUMNS WHERE table_schema = 'public'")
# plan = vn.get_training_plan_generic(df)
# print(plan)
# vn.remove_training_data(id='*')  # remove any previous training data
# vn.train(plan=plan)

vn.ask(question="Show me some file names where sentiment is mixed")

# question = "Show me some file names where sentiment is mixed"

# sql = vn.generate_sql(question)
# print("Generated SQL:\n", sql)

# results = vn.run_sql(sql)
# print("Results:\n", results)

