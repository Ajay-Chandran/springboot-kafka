from kafka.admin import KafkaAdminClient, NewTopic

admin_client = KafkaAdminClient(
    bootstrap_servers="localhost:9092",
    client_id='python-script'
)

topic_list = []
topic_list.append(NewTopic(name="my-test-topic", num_partitions=1, replication_factor=1))

try:
    admin_client.create_topics(new_topics=topic_list, validate_only=False)
    print("Topic created successfully.")
except Exception as e:
    print(f"Topic may already exist or another error occurred: {e}")
