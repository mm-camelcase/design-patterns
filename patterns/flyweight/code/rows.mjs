// A day's 20,000 timetable rows, built twice. First each row makes its own station and line.
// Then the rows ask a pool, which makes each one once and hands it back to every row that asks.

const newStation = name => Object.freeze({ name, platforms: 2 });
const newLine = name => Object.freeze({ name, cars: 8 });

const pooled = make => {
  const made = new Map();
  return name => made.getOrInsertComputed(name, make);
};

const LINES = ['Red', 'Blue', 'Green', 'Amber', 'Purple', 'Grey'];
const two = n => String(n).padStart(2, '0');

const build = (station, line) =>
  Array.from({ length: 20_000 }, (_, i) => ({
    time: `${two(5 + Math.floor(i % 1140 / 60))}:${two(i % 60)}`,
    station: station(`S${two(i % 40 + 1)}`),
    line: line(LINES[i % 6]),
  }));

// The very same object counts once.
const objects = rows => new Set(rows.flatMap(row => [row.station, row.line])).size;

const plain = build(newStation, newLine);
console.log(`plain: ${plain.length} rows, ${objects(plain)} station and line objects`);

const rows = build(pooled(newStation), pooled(newLine));
console.log(`shared: ${rows.length} rows, ${objects(rows)} station and line objects`);

const { time, station, line } = rows[6];
console.log(`row 6: ${time} ${station.name} ${line.name}`);
const same = rows[0].line === rows[6].line;
console.log(`rows 0 and 6 share one Red: ${same}`);
