// Every board must show the same time, so the network has one clock. Whoever asks is handed that one.

enum NetworkClock {
    INSTANCE; // the only one

    private LocalTime now = LocalTime.of(8, 0);

    String time() {
        return now.toString();
    }

    void moveOn(int minutes) {
        now = now.plusMinutes(minutes);
    }
}

class Board {
    final String place;
    final NetworkClock clock;

    Board(String place) {
        this.place = place;
        this.clock = NetworkClock.INSTANCE;
    }

    void show() {
        IO.println(place + " board: " + clock.time());
    }
}

// Nobody hands the control room the clock. It asks for it, as the boards do.
void controlRoomMovesOn(int minutes) {
    NetworkClock.INSTANCE.moveOn(minutes);
}

void main() {
    var park = new Board("Park");
    park.show();
    var harbour = new Board("Harbour");
    harbour.show();

    controlRoomMovesOn(5);
    park.show();
    harbour.show();

    var same = park.clock == harbour.clock;
    IO.println("same clock: " + same);
}
