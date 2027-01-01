// Every stop goes the same way. The order is written once. A kind of train writes one step.

abstract class Train {
    private final String name;

    Train(String name) {
        this.name = name;
    }

    final void stopAt(String station) {
        say("arrives at " + station);
        openDoors();
        say("waits 20 seconds");
        say("closes its doors");
        say("departs");
    }

    abstract void openDoors(); // the open step

    final void say(String what) {
        IO.println(name + " " + what);
    }
}

class MetroTrain extends Train {
    private final int doors;

    MetroTrain(String name, int doors) {
        super(name);
        this.doors = doors;
    }

    @Override
    void openDoors() {
        say("opens all " + doors + " doors");
    }
}

class Tram extends Train {
    private final int asked; // the door where someone pressed the button

    Tram(String name, int asked) {
        super(name);
        this.asked = asked;
    }

    @Override
    void openDoors() {
        say("opens door " + asked + " only");
    }
}

void main() {
    new MetroTrain("R1", 6).stopAt("Park");
    new Tram("T4", 2).stopAt("Park");
}
