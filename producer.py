from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers='localhost:9092')
producer.send('my-test-topic', b'Hello from Python!')
producer.flush()
