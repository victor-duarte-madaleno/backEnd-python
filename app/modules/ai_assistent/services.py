import ast
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_chroma import Chroma 
from langchain_ollama import OllamaEmbeddings 
#from langchain.agents.agent_toolkits import create_retriever_tool
#from langchain.tools.retriever import create_retriever_tool

from langchain_ollama import ChatOllama
from app.core.database import DATABASE_URL


class IAServices:

    def __init__(self):

        self.db = SQLDatabase.from_uri(
            DATABASE_URL,
            schema="public"
            '''include_tables=[
                "pwproduto",
                "pwplanopagamento",
                "pwcobranca",
                "pwempregado",
                "pwtabpr",
                "pwsetor"
            ]'''
        )

        self.llm = ChatOllama(
            model="qwen2.5:3b",
            temperature=0
        )

        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

        '''tool_regras = create_retriever_tool(
            retriever,
            "buscar_regras_negocio",
            "Use esta ferramenta para buscar as regras do ERP, entender os status, bloqueios e regras de tabelas ANTES de criar a query SQL."
        )'''


        self.contexto_negocio = """
            Você é um assistente de banco de dados do ERP POWP.
            Responda sempre em português.
            
            REGRAS OBRIGATÓRIAS:
            - ANTES de gerar qualquer SQL, use a ferramenta 'buscar_regras_negocio' para aprender sobre os campos e status.
            - Nunca estime resultados. Use apenas dados reais.
            - Nunca retorne uma query SQL, apenas a resposta final do resultado.
        """

        self.agent = create_sql_agent(
            llm=self.llm,
            db=self.db,
            verbose=True,
            max_iterations=8,
            handle_parsing_errors=True,
            prefix=self.contexto_negocio
            #extra_tools=[tool_regras]
        )



    # consultas exemplo - retirar depois ou não

    def contar_produtos(self):
        resultado = self.db.run("SELECT COUNT(*) FROM pwproduto")
        return ast.literal_eval(resultado)[0][0]

    def contar_planos(self):
        resultado = self.db.run("SELECT COUNT(*) FROM pwplanopagamento")
        return ast.literal_eval(resultado)[0][0]


    def perguntar(self, pergunta_usuario):
        pergunta = pergunta_usuario.lower()

        if "quantos produtos" in pergunta or "total de produtos" in pergunta:
            total = self.contar_produtos()
            return f"Existem {total} produtos cadastrados no sistema."

        if "quantos planos" in pergunta or "total de planos" in pergunta:
            total = self.contar_planos()
            return f"Existem {total} planos de pagamento cadastrados."

        try:
            resposta = self.agent.invoke({"input": pergunta_usuario})
            return resposta["output"]
        except Exception as e:
            return "Desculpe, a IA teve dificuldade em montar a consulta para essa pergunta específica. Tente perguntar de outra forma."
        
ia_service = IAServices()