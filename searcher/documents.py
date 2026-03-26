from django_elasticsearch_dsl import Document
from django_elasticsearch_dsl.registries import registry

from .models import Flight

@registry.register_document
class FlightDocument(Document):
    class Index: 
        name = 'kibana_sample_data_flights'
        settings = {"number_of_shards": 1, "number_of_replicas" : 0}

    class Django:
        model = Flight
        fields = ["flightNum", "destCityName", "destCountry", "dest", "carrier", "originCityName", "originCountry",
        "origin", "originAirportID", "destAirportID"]