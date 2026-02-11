from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

def chat(resume_text,JD_text):
    prompt_template=ChatPromptTemplate.from_template(
        """
You are an expert career consultant. Compare the following resume and job description

Resume:
{resume}

Job_description:
{JD}

Analyse and provide a structured json response with the following fields:
1.Job title match: describe how well the job title aligns with resume
2.Roles and responsibility: see if the candidate responsibility align with job requirements
3.Years of experience: verify if the candidate meet the required experience
4.Keyword match: identify whether key JD skills appear in the resume
5.Overall match score: give a score showing the overall alignment
6.Summary fit: write a brief summary
7.Suggestion: provide a suggest based on overall match score 

return your result in valid json format

"""

    )

    LLM=ChatOllama(
        model="llama3.1:8b",
        temperature=0.1
    )

    partial=StrOutputParser()
    chain=prompt_template | LLM | partial
    response=chain.invoke(
        {
            "resume":resume_text,
            "JD":JD_text
        }
    )
    return response