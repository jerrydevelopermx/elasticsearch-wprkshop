from django.db import models

 #Create your models here.
from django.db import models

class User(models.Model):
    name = models.CharField(max_length=1000)
    age =  models.IntegerField()
    address = models.TextField()

    def __str__(self):
        return self.name,

class Flight(models.Model):
    flightNum = models.CharField(max_length=200)
    flightTimeMin = models.CharField(max_length=200)
    destCityName = models.CharField(max_length=200)
    destCountry = models.CharField(max_length=200)
    dest = models.CharField(max_length=200)
    carrier = models.CharField(max_length=200)

    originCityName = models.CharField(max_length=200)
    originCountry = models.CharField(max_length=200)
    origin = models.CharField(max_length=200)
    originAirportID = models.CharField(max_length=200)
    destAirportID = models.CharField(max_length=200)

    def __str__(self):
        return self.flightNum

        #   "FlightNum" : "9HY9SWR",
        #   "DestCountry" : "AU",
        #   "OriginWeather" : "Sunny",
        #   "OriginCityName" : "Frankfurt am Main",
        #   "AvgTicketPrice" : 841.2656419677076,
        #   "DistanceMiles" : 10247.856675613455,
        #   "FlightDelay" : false,
        #   "DestWeather" : "Rain",
        #   "Dest" : "Sydney Kingsford Smith International Airport",
        #   "FlightDelayType" : "No Delay",
        #   "OriginCountry" : "DE",
        #   "dayOfWeek" : 0,
        #   "DistanceKilometers" : 16492.32665375846,
        #   "timestamp" : "2026-03-16T00:00:00",
        #   "DestLocation" : {
        #     "lat" : "-33.94609833",
        #     "lon" : "151.177002"
        #   },
        #   "DestAirportID" : "SYD",
        #   "Carrier" : "Kibana Airlines",
        #   "Cancelled" : false,
        #   "FlightTimeMin" : 1030.7704158599038,
        #   "Origin" : "Frankfurt am Main Airport",
        #   "OriginLocation" : {
        #     "lat" : "50.033333",
        #     "lon" : "8.570556"
        #   },
        #   "DestRegion" : "SE-BD",
        #   "OriginAirportID" : "FRA",
        #   "OriginRegion" : "DE-HE",
        #   "DestCityName" : "Sydney",
        #   "FlightTimeHour" : 17.179506930998397,
        #   "FlightDelayMin" : 0