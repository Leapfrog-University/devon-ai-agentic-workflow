import * as React from 'react';
import { Text, View } from 'react-native';

export function TailwindSmokeTest() {
  return (
    <View className="items-center justify-center rounded-md bg-orange-500 p-4">
      <Text className="text-base font-semibold text-white">
        TailwindCSS + Uniwind working ✓
      </Text>
    </View>
  );
}
