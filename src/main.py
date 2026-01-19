import ollama



class Agent:

    def __init__(self, model: str, expertise: str):
        """
            model: LLM model to use
            expertise: Agente rule
        """

        self.model = model
        self.expertise = expertise
        self.messages = [
            {
                'role': 'system',
                'content': self.expertise
            }
        ]


    def ask(self, user_input: str):
        self.messages.append(
            {
                'role': 'user',
                'content': user_input
            }
        )

        print(f"Agent ({self.model}) is thinking...")
        print(f"User text: {user_input}")
        try:
            response = ollama.chat(model=self.model, messages=self.messages)
            answer = response['message']['content']
            print(f"Gemma answer: {answer}")
            # Adiciona a resposta do bot ao histórico para ele ter "memória"
            self.messages.append({'role': 'assistant', 'content': answer})
            
            return answer
        except Exception as e:
            return f"Erro na comunicação com o modelo: {e}"





imobiliario_expert = Agent(
    model='gemma2:2b', 
    expertise="Você é um corretor de imóveis de luxo em Joao Pessoa. Seja educado e focado em alto padrão."
)
imobiliario_expert.ask(
    "Por favor me indique 3 imoveis em Manaira, quero um apartamento, proximo ao shooping, 2 quartos."
)