route1 = [30, 16]
route2 = [24, 16]
route3 = [50, 16]
route4 = [46, 26]
route5 = [36, 26]
route6 = [40, 26]
route7 = [60]

routes = [route1, route2, route3, route4, route5, route6, route7]

def mogelijke_route(route, touwlengte):
    for lengte in route:
        if lengte > touwlengte/2:
            return False
    return True



def alle_mogelijke_routes(alle_routes, touwlengte):
    i=0
    for r in alle_routes:
        i += 1
        if mogelijke_route(r, touwlengte):
            print("Route " + str(i) + " is een mogelijke route")

if __name__ == "__main__":
    for touwlengte in [50, 60, 70, 80, 90 ,100]:
        print("Touwlengte " + str(touwlengte) + ":")
        alle_mogelijke_routes(routes, touwlengte=touwlengte)
