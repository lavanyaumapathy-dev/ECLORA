from django.core.management.base import BaseCommand
from core.models import Entry
N="https://science.nasa.gov/";H="https://www.nasa.gov/history/";E="https://science.nasa.gov/eclipses/";I="https://www.isro.gov.in/"
DATA="""star|Sirius||Brightest night-sky star, in Canis Major, about 8.6 light years away. Spectral type A, with a white dwarf companion.|N
star|Betelgeuse||Red supergiant in Orion, several hundred light years away.|N
star|Vega||Blue-white star in Lyra, about 25 light years away.|N
deepsky|Orion Nebula||Star-forming emission nebula about 1,300 light years away.|N
deepsky|Andromeda Galaxy||Spiral galaxy about 2.5 million light years away.|N
deepsky|Black Hole||A region where gravity is so strong that light cannot escape past the event horizon.|N
planet|Mercury||Diameter 4,879 km. Year: 88 days.|N
planet|Venus||Diameter 12,104 km. Year: 225 days. Thick carbon dioxide atmosphere.|N
planet|Earth||Diameter 12,756 km. Year: 365.25 days.|N
planet|Mars||Diameter 6,792 km. Year: 687 days.|N
planet|Jupiter||Diameter 142,984 km. Year: 11.9 Earth years.|N
planet|Saturn||Diameter 120,536 km. Year: 29.4 Earth years.|N
planet|Uranus||Diameter 51,118 km. Year: 84 Earth years.|N
planet|Neptune||Diameter 49,528 km. Year: 165 Earth years.|N
agency|NASA||United States space agency, founded 1958.|H
agency|ISRO||Indian Space Research Organisation, founded 1969.|I
agency|ESA||European Space Agency, founded 1975.|https://www.esa.int/
mission|Apollo 11|1969-07-20|First crewed Moon landing: Neil Armstrong and Buzz Aldrin, with Michael Collins in orbit.|H
mission|Chandrayaan-3|2023-08-23|ISRO landed near the lunar south polar region.|I
mission|James Webb Space Telescope|2021-12-25|Infrared space observatory.|N
history|Apollo 1|1967-01-27|A cabin fire during a ground test killed three astronauts. Spacecraft design and safety practice were overhauled.|H
history|Challenger|1986-01-28|Booster O-ring failure in cold weather; seven crew died.|H
history|Columbia|2003-02-01|Wing damage from foam debris led to breakup on re-entry; seven crew died.|H
event|Annular solar eclipse|2027-02-06|Path crosses parts of South America and West Africa.|E
event|Total solar eclipse|2027-08-02|Path crosses southern Spain, North Africa and the Middle East.|E
learn|Wormhole||Speculative: allowed by some solutions of general relativity, never observed.|N
learn|Dark matter||Supported by strong gravitational evidence; its nature is still unknown.|N"""
class Command(BaseCommand):
    def handle(self,*a,**k):
        for line in DATA.splitlines():
            kind,name,date,summary,src=line.split("|")
            Entry.objects.update_or_create(name=name,defaults=dict(kind=kind,date=date or None,summary=summary,source={"N":N,"H":H,"E":E,"I":I}.get(src,src)))
