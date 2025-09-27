import { PrismaClient } from "../app/generated/prisma";

const prisma = new PrismaClient();

async function main() {
  console.log("Start seeding...");

  // Create or update user 1
  const user1 = await prisma.user.upsert({
    where: { email: "xavigonzalvo@gmail.com" },
    update: {},
    create: {
      name: "Xavi Gonzalvo",
      email: "xavigonzalvo@gmail.com",
    },
  });

  // Create or update user 2
  const user2 = await prisma.user.upsert({
    where: { email: "antonionm2011@gmail.com" },
    update: {},
    create: {
      name: "Antonio NM",
      email: "antonionm2011@gmail.com",
    },
  });

  console.log(`Created/updated users:`);
  console.log(`- ${user1.name} (${user1.email})`);
  console.log(`- ${user2.name} (${user2.email})`);

  console.log("Seeding finished.");
}

main()
  .then(async () => {
    await prisma.$disconnect();
  })
  .catch(async (e) => {
    console.error(e);
    await prisma.$disconnect();
    process.exit(1);
  });
