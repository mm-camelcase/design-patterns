// Saturday's timetable is copied from the weekday one, then changed. How deep did the copy go?

const weekdayTimetable = () => [
  { time: '06:00', line: 'Red' },
  { time: '06:10', line: 'Blue' },
  { time: '06:20', line: 'Red' },
];

let weekday = weekdayTimetable();
console.log(`Weekday first train: ${weekday[0].time}`);
let saturday = [...weekday]; // a new list, the same rows
saturday[0].time = '07:30';
console.log(`Saturday first train: ${saturday[0].time}`);
console.log(`Weekday first train: ${weekday[0].time}`);

weekday = weekdayTimetable(); // start again
console.log(`Weekday first train: ${weekday[0].time}`);
saturday = structuredClone(weekday); // a new list, new rows
saturday[0].time = '07:30';
console.log(`Saturday first train: ${saturday[0].time}`);
console.log(`Weekday first train: ${weekday[0].time}`);
