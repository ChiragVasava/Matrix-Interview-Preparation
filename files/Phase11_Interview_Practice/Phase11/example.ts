interface Run {
  id: number;
  status: "passed" | "failed";
}

class Store<T extends { id: number }> {
  constructor(private items: T[]) {}

  find(id: number): T | undefined {
    return this.items.find(item => item.id === id);
  }
}

const runs = new Store<Run>([{ id: 1, status: "passed" }]);
console.log(runs.find(1)?.status);
console.log(runs.find(2)?.status ?? "Missing");
