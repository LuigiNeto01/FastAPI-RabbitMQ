import pika, json, time

# Conexão com RabbitMQ (mesmas credenciais que no RpcClient)
credentials = pika.PlainCredentials("admin", "admin")
parameters = pika.ConnectionParameters(host="localhost", credentials=credentials)

connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# Declara a fila "tasks_queue" (caso não exista)
channel.queue_declare(queue="tasks_queue")

def processar_dado(dado):
    # Simula uma tarefa demorada (3 segundos)
    time.sleep(3)
    # Retorna o texto em maiúsculo
    return {"resultado": dado.upper()}

def callback(ch, method, props, body):
    # Função executada quando chega mensagem na fila
    data = json.loads(body)
    print("Processando:", data)

    # Executa a função de processamento
    result = processar_dado(data["texto"])

    # Publica a resposta de volta na fila do cliente (props.reply_to)
    ch.basic_publish(
        exchange="",
        routing_key=props.reply_to,  # fila de resposta definida pelo cliente
        properties=pika.BasicProperties(
            correlation_id=props.correlation_id  # mantém o ID para o cliente identificar a resposta
        ),
        body=json.dumps(result),
    )

    # Confirma que a mensagem foi processada
    ch.basic_ack(delivery_tag=method.delivery_tag)

# Configura o consumo da fila "tasks_queue"
channel.basic_consume(queue="tasks_queue", on_message_callback=callback)

print("Worker aguardando tarefas...")
channel.start_consuming()  # Loop infinito ouvindo a fila
