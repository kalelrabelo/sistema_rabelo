
import ollama
import os
# CORREÇÃO LUA: Dependência de serviço pago (OpenAI/GPT) - Chamadas diretas a modelos pagos geram custo e dependência.

# Configurar o cliente Ollama
# Assumimos que o Ollama está rodando localmente na porta padrão (11434)
# ollama_host = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
# client = ollama.Client(host=ollama_host)


def generate_product_description(product_name, material, stones, category, additional_info=None):
    """Gera uma descrição de produto usando a API OpenAI."""
    prompt = f"Crie uma descrição de produto para uma joia.\n"
    prompt += f"Nome: {product_name}\n"
    prompt += f"Material: {material}\n"
    if stones: prompt += f"Pedras: {stones}\n"
    prompt += f"Categoria: {category}\n"
    if additional_info: prompt += f"Informações Adicionais: {additional_info}\n"
    prompt += "Descrição: "

    try:
        # Use o cliente Ollama para gerar a descrição
        # Certifique-se de que o modelo 'llama2' (ou outro de sua escolha) esteja disponível no Ollama
        response = ollama.generate(model='llama2', prompt=prompt)
        return response['response'].strip()
    except Exception as e:
        return f"Erro ao gerar descrição com Ollama: {e}"

# Exemplo de uso (para testes)
if __name__ == "__main__":
    # Para testar, defina a variável de ambiente OPENAI_API_KEY
    # os.environ["OPENAI_API_KEY"] = "sua_chave_aqui"
    # print(generate_product_description("Anel Solitário", "Ouro 18K", "Diamante", "Anel", "Perfeito para noivado."))
    pass


