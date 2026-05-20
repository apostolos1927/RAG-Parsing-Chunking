# Databricks notebook source
# MAGIC %md
# MAGIC # Beyond Prompts – RAG & Context Engineering
# MAGIC
# MAGIC - Prompts alone stop working  
# MAGIC - Models lack up-to-date knowledge 
# MAGIC - Hallucinations increase 
# MAGIC
# MAGIC Move from **Prompt Engineering → Context Engineering + RAG**

# COMMAND ----------

# MAGIC %md
# MAGIC ## Prompt Engineering Basics
# MAGIC
# MAGIC Prompts are how we talk to models:
# MAGIC - Give instructions  
# MAGIC - Provide examples  
# MAGIC - Define roles  
# MAGIC
# MAGIC Prompts only control *behavior*, not *knowledge*. Prompt Engineering cannot fix missing data

# COMMAND ----------

# MAGIC %md
# MAGIC ### Limits of Prompting
# MAGIC
# MAGIC Prompts cannot solve:
# MAGIC - **Knowledge cutoff** (no future info)  
# MAGIC - **Hallucinations** (fake answers)  
# MAGIC - **Ambiguity** (wrong interpretation)  
# MAGIC
# MAGIC This is where RAG comes in

# COMMAND ----------

# MAGIC %md
# MAGIC ## Retrieval Augmented Generation (RAG)
# MAGIC
# MAGIC Instead of relying on memory:
# MAGIC We **inject real data at runtime**
# MAGIC
# MAGIC - More accurate  
# MAGIC - Up-to-date  
# MAGIC - Grounded answers  

# COMMAND ----------

# MAGIC %md
# MAGIC ### How RAG Works
# MAGIC
# MAGIC 3 simple steps:
# MAGIC 1.  **Retrieve** relevant data  
# MAGIC 2.  **Augment** the prompt  
# MAGIC 3.  **Generate** answer from data  
# MAGIC
# MAGIC Model answers using *provided context*, not memory

# COMMAND ----------

# MAGIC %md
# MAGIC ### The Context Problem
# MAGIC
# MAGIC More data ≠ better results
# MAGIC
# MAGIC Common issues:
# MAGIC -  **Context Poisoning** → irrelevant info  
# MAGIC -  **Lost in the Middle** → ignored details in the middle of the prompt, reads the start and the end  

# COMMAND ----------

# MAGIC %md
# MAGIC ## Context Engineering
# MAGIC
# MAGIC Context = everything the model sees:
# MAGIC - System instructions  
# MAGIC - Retrieved data  
# MAGIC - Chat history  
# MAGIC - User constraints  
# MAGIC
# MAGIC **Right information, at the right time**

# COMMAND ----------

# MAGIC %md
# MAGIC ### System Prompt Design
# MAGIC
# MAGIC A good system prompt includes:
# MAGIC -  Role → "You are a data expert"  
# MAGIC -  Constraints → "Do not guess"  
# MAGIC -  Format → JSON / table / markdown  
# MAGIC
# MAGIC Think of it as the model’s rulebook

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Grounding & Filtering
# MAGIC
# MAGIC Prevent hallucinations:
# MAGIC -  Use only retrieved data  
# MAGIC -  Reject missing info  
# MAGIC
# MAGIC Improve relevance:
# MAGIC - Filter by metadata (date, category, etc.)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Managing Conversations
# MAGIC
# MAGIC Context grows over time → must control it:
# MAGIC -  Remove old messages  
# MAGIC -  Summarize history  
# MAGIC -  Keep only key facts  
# MAGIC
# MAGIC Stay within token limits

# COMMAND ----------

# MAGIC %md
# MAGIC ## Context Limits & Tokens
# MAGIC
# MAGIC Every model has a limit:
# MAGIC - Input tokens  
# MAGIC - Output tokens  
# MAGIC
# MAGIC ⚠️ Too much context:
# MAGIC - Slower responses  
# MAGIC - Worse reasoning  
# MAGIC
# MAGIC Treat tokens like a **budget**

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/context engineering.JPG)

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Cost Optimization
# MAGIC
# MAGIC Reduce cost & improve speed:
# MAGIC -  Retrieve only what’s needed  
# MAGIC -  Rerank top results  
# MAGIC -  Avoid large dumps of data  
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/tokenoptimization.JPG)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Chunking Strategies
# MAGIC
# MAGIC Chunking = splitting documents into smaller pieces for retrieval.
# MAGIC
# MAGIC Important:
# MAGIC - Too big → noisy results  
# MAGIC - Too small → missing context  

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why Chunking Matters
# MAGIC
# MAGIC RAG retrieves **chunks, not documents**
# MAGIC
# MAGIC So chunk quality directly affects:
# MAGIC - Accuracy  
# MAGIC - Cost  
# MAGIC - Performance  

# COMMAND ----------

# MAGIC %md
# MAGIC ###  1. Fixed-Size Chunking
# MAGIC
# MAGIC Split text into equal sizes (e.g., 500 tokens)
# MAGIC
# MAGIC  Pros:
# MAGIC - Simple  
# MAGIC - Fast  
# MAGIC
# MAGIC  Cons:
# MAGIC - Breaks meaning  
# MAGIC - Cuts sentences  

# COMMAND ----------

# MAGIC %md
# MAGIC ###  2. Semantic Chunking
# MAGIC
# MAGIC Split based on meaning:
# MAGIC - Keeps related sentences together  
# MAGIC - Preserves ideas  
# MAGIC
# MAGIC  Pros:
# MAGIC - Better accuracy  
# MAGIC - More natural chunks  
# MAGIC
# MAGIC  Cons:
# MAGIC - Slower  
# MAGIC - More complex  

# COMMAND ----------

# MAGIC %md
# MAGIC ###  3. Sliding Window Chunking
# MAGIC
# MAGIC Create overlapping chunks:
# MAGIC - Each chunk shares content with the next  
# MAGIC
# MAGIC  Pros:
# MAGIC - Preserves context  
# MAGIC - Better recall  
# MAGIC
# MAGIC  Cons:
# MAGIC - Higher cost  
# MAGIC - Duplicate data  

# COMMAND ----------

# MAGIC %md
# MAGIC **Chunking methods**

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/chunking.JPG)

# COMMAND ----------

# MAGIC %md
# MAGIC **Advanced chunking method**

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/adchunking.JPG)

# COMMAND ----------

# MAGIC %md
# MAGIC ##  Trade-offs
# MAGIC
# MAGIC | Method | Strength | Weakness |
# MAGIC |--------|--------|----------|
# MAGIC | Fixed | Fast | Low accuracy |
# MAGIC | Semantic | Accurate | Slower |
# MAGIC | Sliding | Context-rich | Expensive |

# COMMAND ----------

# MAGIC %md
# MAGIC ##  Final Summary
# MAGIC
# MAGIC - Prompt engineering improves behavior  
# MAGIC - RAG adds missing knowledge  
# MAGIC - Context engineering controls everything  
# MAGIC - Chunking determines retrieval quality  

# COMMAND ----------

# MAGIC
# MAGIC
# MAGIC %md
# MAGIC # Document Parsing and Chunking
# MAGIC
# MAGIC **Raw PDF → Parsed JSON → Clean Text → Chunks**
# MAGIC
# MAGIC ---
# MAGIC Most RAG systems fail *before retrieval*:
# MAGIC - Poor parsing
# MAGIC - Messy text
# MAGIC - Bad chunking
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/process.JPG)

# COMMAND ----------

# MAGIC %md
# MAGIC # Setup & Demo Data

# COMMAND ----------

# MAGIC %pip install reportlab
# MAGIC %pip install --upgrade typing_extensions
# MAGIC %pip install --upgrade pydantic langchain-core langchain-text-splitters

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
import os
from PIL import Image, ImageDraw

pdf_path = "/Workspace/Users/apostolos1927@gmail.com/Building Retrieval Agent/demo_ai_healthcare_large.pdf"


# ---- Create PDF ----
c = canvas.Canvas(pdf_path, pagesize=letter)
width, height = letter

def add_paragraph(text, y):
    for line in text.split("\n"):
        c.drawString(80, y, line)
        y -= 15
    return y

# -------- Page 1 --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "AI in Healthcare - Introduction")
y -= 30

c.setFont("Helvetica", 10)
text = """Artificial Intelligence (AI) is revolutionizing healthcare by enabling faster and more accurate decision-making.

Hospitals and research institutions are leveraging AI to process large volumes of medical data, including imaging, patient records, and clinical trials.

This transformation is improving patient outcomes while reducing operational costs."""
y = add_paragraph(text, y)

c.showPage()

# -------- Page 2 --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "Core Applications of AI")
y -= 30

c.setFont("Helvetica", 10)
text = """AI applications in healthcare include:

- Medical imaging analysis using deep learning
- Predictive analytics for patient risk scoring
- Drug discovery using generative models
- Virtual assistants for patient engagement

These applications are already being deployed in hospitals worldwide."""
y = add_paragraph(text, y)

c.showPage()

# -------- Page 3 (Table-like content) --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "Healthcare AI Use Case Comparison")
y -= 40

data = [
    ["Use Case", "Benefit", "Challenge"],
    ["Imaging", "High accuracy", "Data quality"],
    ["Predictive Models", "Early detection", "Bias risk"],
    ["Drug Discovery", "Faster R&D", "High cost"],
]

table = Table(data)
table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.grey),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 1, colors.black)
]))

table.wrapOn(c, width, height)
table.drawOn(c, 80, 600)

c.showPage()

# -------- Page 4 (Image) --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "AI System Architecture")
y -= 40



c.setFont("Helvetica", 10)
text = """The diagram above represents a simplified AI pipeline.

It includes:
- Data ingestion
- Model training
- Inference layer
- Monitoring system

Each component plays a critical role in ensuring reliable AI deployment."""
y = add_paragraph(text, 450)

c.showPage()

# -------- Page 5 --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "Challenges and Future Directions")
y -= 30

c.setFont("Helvetica", 10)
text = """Despite its promise, AI in healthcare faces several challenges:

- Regulatory compliance
- Data privacy concerns
- Model interpretability
- Integration with legacy systems

Future advancements will focus on explainable AI and real-time decision systems."""
y = add_paragraph(text, y)

c.showPage()

# -------- Page 6 --------
y = 750
c.setFont("Helvetica-Bold", 14)
c.drawString(80, y, "Conclusion")
y -= 30

c.setFont("Helvetica", 10)
text = """AI is set to become a core component of modern healthcare systems.

Organizations that invest early in AI capabilities will gain a significant competitive advantage.

The key to success lies in combining strong data pipelines with robust machine learning models."""
y = add_paragraph(text, y)

c.save()

print(f"Larger demo PDF created at: {pdf_path}")

# COMMAND ----------

# MAGIC %md
# MAGIC # Parse PDF into Structured Data
# MAGIC
# MAGIC We convert raw documents into structured JSON using `ai_parse_document`.
# MAGIC
# MAGIC The `ai_parse_document` function accepts options such as:
# MAGIC - **`version`**: The parser version to use (e.g., `'2.0'`).
# MAGIC - **`imageOutputPath`**: Where to store extracted images.
# MAGIC - **`descriptionElementTypes`**: Which elements to extract (e.g., `*`, `table`, `image`, `text`).
# MAGIC
# MAGIC This step extracts:
# MAGIC - Text
# MAGIC - Layout

# COMMAND ----------

# MAGIC %md
# MAGIC ### Python Version

# COMMAND ----------

from pyspark.sql.functions import expr

docs_df = spark.read.format("binaryFile").load(pdf_path)

parsed_df = docs_df.withColumn(
    "parsed_content",
    expr("""
        ai_parse_document(content, map(
            "version", "2.0"
        ))
    """)
).drop("content")

display(parsed_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### SQL Version

# COMMAND ----------

parsed_df_sql = spark.sql(f"""
SELECT
  path,
  ai_parse_document(
    content,
    map(
      'version', '2.0'
    )
  ) as parsed_content
FROM read_files('{pdf_path}', format => 'binaryFile')""")

display(parsed_df_sql)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Inspect Parsed Output
# MAGIC
# MAGIC The parser returns structured JSON.
# MAGIC
# MAGIC Key fields:
# MAGIC - pages
# MAGIC - elements
# MAGIC - metadata

# COMMAND ----------

from pyspark.sql.functions import expr

display(
    parsed_df.select(
        "path",
        expr("parsed_content:document:pages"),
        expr("parsed_content:document:elements"),
        expr("parsed_content:metadata")
    )
)

# COMMAND ----------

# MAGIC %md
# MAGIC # Convert JSON to Clean Text
# MAGIC
# MAGIC Raw parsed output is not ideal for LLMs.
# MAGIC
# MAGIC We’ll transform it into:
# MAGIC - Clean text
# MAGIC - Page-separated format
# MAGIC - Concatenate all text elements into a single plain text string
# MAGIC - Fast and cheap
# MAGIC - Loses important structure and semantics.

# COMMAND ----------

import json
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType

def extract_text(json_str):
    try:
        doc = json.loads(json_str)
        elements = doc.get("document", {}).get("elements", [])
        
        output = []
        current_page = None
        
        for el in elements:
            page = el.get("bbox", [{}])[0].get("page_id") if el.get("bbox") else None
            
            if page != current_page:
                output.append("\n== page ==\n")
                current_page = page
            
            content = el.get("content") or el.get("description")
            if content:
                output.append(content)
        
        return "\n".join(output)
    
    except Exception as e:
        return str(e)

extract_udf = udf(extract_text, StringType())

clean_df = parsed_df.withColumn(
    "clean_text",
    extract_udf(parsed_df["parsed_content"].cast("string"))
)

display(clean_df.select("clean_text"))

# COMMAND ----------

# MAGIC %md
# MAGIC # LLM-Based Cleaning
# MAGIC
# MAGIC This produces cleaner, structured markdown — but costs more.
# MAGIC
# MAGIC Use LangChain’s `RecursiveCharacterTextSplitter` to split the text
# MAGIC
# MAGIC Automatically handles chunking and overlap

# COMMAND ----------

ENDPOINT = "databricks-gpt-oss-20b"

llm_df = parsed_df.withColumn(
    "markdown_text",
    expr(f"""
        ai_query(
            '{ENDPOINT}',
            CONCAT(
                'Convert this JSON into clean markdown. Use == page == as separator:\\n',
                CAST(parsed_content AS STRING)
            ),
            responseFormat => '{{"type":"text"}}'
        )
    """)
)

display(llm_df.select("markdown_text"))

# COMMAND ----------

# MAGIC %md
# MAGIC # Chunk Text for Retrieval
# MAGIC
# MAGIC We now split text into smaller pieces for:
# MAGIC - Embeddings
# MAGIC - Vector search
# MAGIC
# MAGIC Good chunking = better retrieval

# COMMAND ----------

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,  # reduce chunk size to 300 to see overlap clearly 
    chunk_overlap=50,
    separators=["\n== page ==\n", "\n\n", "\n", " ", ""]
)

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, StringType
import pandas as pd

schema = StructType([
    StructField("path", StringType()),
    StructField("chunk", StringType())
])

# Splitting their text into smaller chunks and returning a new DataFrame where each row = one chunk which is exactly what you need for RAG
def split_chunks(iterator):
    for pdf in iterator:
        rows = []
        for _, row in pdf.iterrows():
            text = row["clean_text"]
            path = row["path"]
            
            if text:
                chunks = splitter.split_text(text)
                for c in chunks:
                    rows.append((path, c))
        
        yield pd.DataFrame(rows, columns=["path", "chunk"])

chunk_df = clean_df.select("path", "clean_text").mapInPandas(split_chunks, schema)

display(chunk_df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Save Results
# MAGIC
# MAGIC Store chunks for:
# MAGIC - Embeddings
# MAGIC - Vector search

# COMMAND ----------

chunk_df.write.format("delta").mode("overwrite").saveAsTable("main.default.demo_chunks")

display(spark.table("main.default.demo_chunks"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Key Insight
# MAGIC
# MAGIC **Your retrieval quality is only as good as your chunks.**