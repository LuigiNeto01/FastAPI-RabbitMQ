import pika
import uuid
import json
from app.config import RABBITMQ_USER, RABBITMQ_PASS, RABBITMQ_HOST, RABBITMQ_PORT

# Classe que implementa o cliente RPC (Request/Reply) para RabbitMQ
class RpcClient:
    def __init__(self):
        # Credenciais para conectar ao RabbitMQ
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        parameters = pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT, credentials=credentials)
        connection = pika.BlockingConnection(parameters)

        # Abre uma conexão com o servidor RabbitMQ
        self.connection = pika.BlockingConnection(parameters)
        # Cria um canal de comunicação lógico dentro da conexão
        self.channel = self.connection.channel()

        # Cria uma fila exclusiva (temporária) para receber respostas
        result = self.channel.queue_declare(queue="", exclusive=True)
        self.callback_queue = result.method.queue

        # Configura consumo dessa fila de resposta
        self.channel.basic_consume(
            queue=self.callback_queue,
            on_message_callback=self.on_response,
            auto_ack=True,
        )
        # Variáveis de controle da resposta
        self.response = None
        self.corr_id = None

    def on_response(self, ch, method, props, body):
        # Callback chamado quando chega uma mensagem na fila de resposta
        # Confere se o correlation_id bate com a requisição enviada
        if self.corr_id == props.correlation_id:
            # Se for a resposta da minha requisição, guarda o resultado
            self.response = json.loads(body)

    def call(self, payload: dict):
        # Envia uma requisição para a fila "tasks_queue"
        self.response = None
        self.corr_id = str(uuid.uuid4())  # gera ID único para identificar a resposta

        self.channel.basic_publish(
            exchange="",  # sem exchange (usa a default)
            routing_key="tasks_queue",  # fila que o worker está escutando
            properties=pika.BasicProperties(
                reply_to=self.callback_queue,      # define a fila de resposta
                correlation_id=self.corr_id,       # marca o ID para identificar a resposta
            ),
            body=json.dumps(payload),  # mensagem em JSON
        )

        # Aguarda até a resposta chegar (fica escutando a fila)
        while self.response is None:
            self.connection.process_data_events()

        return self.response
