import re

# Tenta importar NLTK com fallback
try:
    import nltk
except Exception:
    nltk = None

# Tenta garantir que os dados do NLTK estejam disponíveis
if nltk is not None:
    for res in ('tokenizers/punkt', 'corpora/stopwords'):
        try:
            nltk.data.find(res)
        except Exception:
            try:
                nltk.download(res.split('/')[-1])
            except Exception:
                pass

# Tenta usar o tokenizador e as stopwords do NLTK; se não estiverem
# disponíveis, fornece implementações de fallback
use_nltk = True
try:
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords
    stop_words = set(stopwords.words('portuguese'))
    # verificação rápida de que o tokenizador funciona
    _ = word_tokenize("teste")
except Exception:
    use_nltk = False
    # tokenizador de fallback simples (mantém palavras/seqüências alfanuméricas)
    def word_tokenize(text):
        return re.findall(r"\b\w+\b", text, flags=re.UNICODE)

    # pequeno conjunto de stopwords em português (palavras comuns)
    stop_words = set([
        'e','a','o','que','de','do','da','em','um','uma','por','para','com',
        'não','se','os','as','no','na','dos','das','ao','à','às','é','isso',
        'esse','esta','como','mais','mas','foi','sua','seu','já','sobre','entre',
        'quando','qual','quem','onde'
    ])

#Banco simples de intenções (intents)
intents ={
    "saudacao": {
        "exemplos": ["Oi", "Olá", "Bom dia", "Boa tarde", "Boa noite"],
        "respostas": ["Olá! Como posso ajudar?", "Oi! Em que posso ser útil?"]
    },
    "despedida": {
        "exemplos": ["Tchau", "Até logo", "Adeus"],
        "respostas": ["Até mais!", "Tchau! Volte sempre."]
    },
    "agradecimento": {
        "exemplos": ["Obrigado", "Obrigada", "Valeu"],
        "respostas": ["De nada!", "À disposição!"]
    }
}
#Função para processamento de (NLP básico)
def processar_frase(frase):
    tokens = word_tokenize(frase.lower())
    filtrados = [t for t in tokens if t not in stop_words]
    return filtrados
#Identificar função de intenção
def identificar_intencao(frase):
    tokens = processar_frase(frase)
    for intencao, dados in intents.items():
        for exemplo in dados["exemplos"]:
            exemplo_tokens = processar_frase(exemplo)
            if exemplo_tokens and all(token in tokens for token in exemplo_tokens):
                return intencao
    return "desconhecido"
#Função para obter resposta
import random 

def obter_resposta(intencao):
    if intencao in intents:
        return random.choice(intents[intencao]["respostas"])
    else:
        return "Desculpe, não entendi. Pode reformular?"

#Função treinar() para adicionar novas frases
def treinar(intent, frase):
    frase = frase.lower()
    if intent not in intents:
        intents[intent] = {"exemplos": [], "respostas": ["Ok!"]}
    intents[intent]["exemplos"].append(frase)
    print(f"Frase '{frase}' adicionada à intenção '{intent}'!")
#Função principal do chatbot
def iniciar_chat():
    print("Chatbot iniciado! Digite 'sair' para encerrar.")
    
    while True:
        mensagem = input("Você: ")
        
        if mensagem == "sair":
            print("Chatbot encerrado. Até mais!")
            break
        
        intencao = identificar_intencao(mensagem)
        resposta = obter_resposta(intencao)
        
        print("Chatbot:", resposta)

    


# Iniciar o chatbot
if __name__ == "__main__":
    iniciar_chat()