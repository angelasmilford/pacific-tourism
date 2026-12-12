import {
  CircleMarker,
  MapContainer,
  Popup,
  TileLayer,
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

type DestinationMapProps = {
  name: string;
  latitude: number;
  longitude: number;
};

export default function DestinationMap({
  name,
  latitude,
  longitude,
}: DestinationMapProps) {
  return (
    <MapContainer
      center={[latitude, longitude]}
      zoom={12}
      scrollWheelZoom={false}
      className="destination-map"
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />

      <CircleMarker
        center={[latitude, longitude]}
        radius={10}
        pathOptions={{ color: "#0f766e" }}
      >
        <Popup>{name}</Popup>
      </CircleMarker>
    </MapContainer>
  );
}