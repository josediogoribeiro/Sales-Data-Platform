import LeafleatMap from "./components/MainMap";
import Sidebar from "./components/MainSideBar";
import { GraphQlCities } from "./interface";

const getMapaData = async (search: string) => {
  "use server";

  const headers = {
    "content-type": "application/json",
  };

  const options = {
    method: "POST",
    headers,
    body: JSON.stringify({ search }),
  };

  try {
    console.log("Fetching data with body:", options.body);

    const response = await fetch(`${process.env.NEXT_PUBLIC_URL}/api/cities`, options);

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Failed to fetch data: ${response.statusText}. Server Response: ${errorText}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Error fetching map data:", error);
    return { data: { query: [] } };
  }
};


const updatePoint = async (id: number, latitude: number, longitude: number) => {
  "use server";

  const headers = {
    "content-type": "application/json",
  };

  const options = {
    method: "PUT",
    headers,
    body: JSON.stringify({
      latitude: latitude,
      longitude: longitude,
    }),
  };

  try {
    const response = await fetch(`${process.env.NEXT_PUBLIC_URL}/api/cities/${id}`, options);
    if (!response.ok) {
      throw new Error(`Failed to update point: ${response.statusText}`);
    }
    return await response.json();
  } catch (error) {
    console.error("Error updating point:", error);
    return null;
  }
};

export default async function Home({ searchParams }: { searchParams: any }) {
  const params: any = await searchParams;
  const search: string = params?.search ?? "";

  const mapa_data: GraphQlCities = await getMapaData(search);
  const queryData = mapa_data?.data?.query ?? [];

  return (
    <div className="h-[100vh] w-full">
      <nav className="w-[250px] h-full absolute left-0">
        <Sidebar searchValue={search} />
      </nav>
      <main className="h-full" style={{ marginLeft: 250 }}>
        <LeafleatMap query={queryData} updatePoint={updatePoint} />
      </main>
    </div>
  );
}
